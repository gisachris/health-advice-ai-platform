from fastapi import APIRouter
from app.api.v1 import advice

router = APIRouter()
router.include_router(advice.router, prefix="/v1", tags=["advice"])
