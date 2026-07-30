import os
from fastapi import FastAPI, HTTPException, status
from anthropic import Anthropic
from app.schemas import ChatRequest, ChatResponse
from app.state import get_session_history, update_session_history, clean_and_truncate_history

app = FastAPI(
    title="AI Medical Study Assistant",
    description="An interactive API to support medical students with stateful study sessions."
)

# Initialize Anthropic Client (reads ANTHROPIC_API_KEY from environment)
api_key = os.getenv("ANTHROPIC_API_KEY")
if not api_key:
    # We do not crash on import, but we will warn or handle gracefully
    print("[WARNING] ANTHROPIC_API_KEY environment variable is not set.")

anthropic_client = Anthropic(api_key=api_key)

SYSTEM_PROMPT = (
    "You are a highly knowledgeable AI Medical Study Assistant designed to support medical students and clinicians. "
    "Your tone should be professional and academic.\n\n"
    "CRITICAL CONSTRAINTS:\n"
    "1. You must ONLY discuss medical, clinical, and healthcare-related topics.\n"
    "2. If the user asks an unrelated question (such as the weather, sports, or general off-topic conversation), "
    "you must politely refuse to answer, restate your boundaries, and immediately steer the user back to the "
    "current disease being studied in the chat history.\n"
    "3. Keep track of the diseases and topics currently being analyzed in the conversation."
)

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    if not api_key:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Anthropic API key is not configured on the server."
        )

    try:
        # 1. Fetch current session state
        history = get_session_history(request.session_id)
        
        # 2. Append new user turn
        history.append({"role": "user", "content": request.message})
        
        # 3. Clean and safely truncate history to fit within context/token budgets
        sanitized_history = clean_and_truncate_history(history, max_turns=30)
        
        # 4. Generate response from Claude
        response = anthropic_client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            messages=sanitized_history
        )
        
        assistant_reply = response.content[0].text
        
        # 5. Append assistant reply to state
        sanitized_history.append({"role": "assistant", "content": assistant_reply})
        
        # 6. Save updated state back to the store
        update_session_history(request.session_id, sanitized_history)
        
        return ChatResponse(
            session_id=request.session_id,
            response=assistant_reply,
            history_depth=len(sanitized_history)
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred while communicating with the AI service: {str(e)}"
        )
