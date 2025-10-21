from fastapi import APIRouter

router = APIRouter()

@router.get("/status")
async def get_analysis_status():
    return {"status": "Analysis service running"}