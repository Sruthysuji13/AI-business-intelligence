from fastapi import APIRouter # type: ignore
from services.correlation_service import CorrelationService

router = APIRouter(
    prefix="/api",
    tags=["Correlation"]
)

correlation_service = CorrelationService()


@router.get("/correlation")
def get_correlation():

    return correlation_service.get_correlation_matrix()