from app.schemas.advice import HealthAdviceRequest, HealthAdviceResponse


class AIService:
    def __init__(self):
        # Initialize LLM client here in the future
        pass

    async def generate_health_advice(self, request: HealthAdviceRequest) -> HealthAdviceResponse:
        # Mocking the AI model's response for scaffolding purposes
        # This will be replaced with actual LLM calls later.
        
        # Simple urgency heuristic as a placeholder
        urgency = "low"
        query_lower = request.query.lower()
        if any(w in query_lower for w in ["chest pain", "breathing", "unconscious", "stroke"]):
            urgency = "emergency"
        elif any(w in query_lower for w in ["severe", "bleeding", "broken"]):
            urgency = "high"
        elif any(w in query_lower for w in ["fever", "cough", "pain"]):
            urgency = "medium"

        advice_text = (
            f"Based on your query: '{request.query}', here is some general information. "
            "Please rest, stay hydrated, and monitor your symptoms. "
            "If your condition worsens or if you have severe symptoms, seek medical care immediately."
        )
        
        suggested = ["General Practitioner"]
        if urgency == "emergency":
            advice_text = "EMERGENCY: Please call emergency services (e.g., 911) or go to the nearest emergency room immediately."
            suggested = ["Emergency Physician"]

        return HealthAdviceResponse(
            advice=advice_text,
            urgency_level=urgency,
            suggested_specialists=suggested
        )


ai_service = AIService()
