from fastapi import APIRouter # type: ignore
from services.cleaning_service import CleaningService

router = APIRouter(
    prefix="/api",
    tags=["Cleaning"]
)

cleaning_service = CleaningService()


@router.get("/cleaning")
def analyze_dataset():

    return cleaning_service.analyze_dataset()