from fastapi import APIRouter # type: ignore
from models.ml_request import MLRecommendationRequest
from services.ml_recommendation_service import MLRecommendationService

router = APIRouter(
    prefix="/api",
    tags=["Machine Learning"]
)

ml_service = MLRecommendationService()


@router.post("/recommendation")
def recommend_models(request: MLRecommendationRequest):

    return ml_service.recommend(request)