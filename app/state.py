from typing import Dict, List

# In-memory session store: {session_id: [messages]}
SESSION_STORE: Dict[str, List[dict]] = {}

def get_session_history(session_id: str) -> List[dict]:
    """Retrieves or initializes the conversation history for a session."""
    if session_id not in SESSION_STORE:
        SESSION_STORE[session_id] = []
    return SESSION_STORE[session_id]

def update_session_history(session_id: str, history: List[dict]):
    """Saves the updated conversation state back to the store."""
    SESSION_STORE[session_id] = history

def clean_and_truncate_history(messages: list, max_turns: int = 20) -> list:
    """
    Safely keeps the history alternating and ensures it begins with a 'user' role.
    Truncates history if it exceeds the maximum turn threshold.
    """
    if len(messages) <= max_turns:
        return messages
        
    slice_index = len(messages) - max_turns
    
    # Ensure the history starts with a 'user' message
    if messages[slice_index]["role"] == "assistant":
        slice_index += 1
        
    return messages[slice_index:]
