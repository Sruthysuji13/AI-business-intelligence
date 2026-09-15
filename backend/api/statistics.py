from fastapi import APIRouter # type: ignore
from services.statistics_service import StatisticsService

router = APIRouter(
    prefix="/api",
    tags=["Statistics"]
)

statistics_service = StatisticsService()


@router.get("/statistics")
def get_statistics():

    return statistics_service.get_statistics()