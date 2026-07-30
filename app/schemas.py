from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    session_id: str = Field(
        ...,
        description="Unique identifier for the user session to maintain state continuity."
    )
    message: str = Field(
        ...,
        description="The medical student's input question."
    )

class ChatResponse(BaseModel):
    session_id: str = Field(..., description="The active session identifier.")
    response: str = Field(..., description="The assistant's clinical response.")
    history_depth: int = Field(..., description="Total message turns currently stored in memory.")
