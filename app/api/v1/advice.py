from fastapi import APIRouter, HTTPException
from app.schemas.advice import HealthAdviceRequest, HealthAdviceResponse
from app.services.ai_service import ai_service

router = APIRouter()


@router.post("/advice", response_model=HealthAdviceResponse, summary="Get AI health advice")
async def get_health_advice(request: HealthAdviceRequest):
    """
    Submit health symptoms or queries to get AI-powered advice, urgency categorization, and recommendation of specialist types.
    """
    try:
        response = await ai_service.generate_health_advice(request)
        return response
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred while generating health advice: {str(e)}"
        )
