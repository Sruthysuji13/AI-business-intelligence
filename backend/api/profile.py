from fastapi import APIRouter  # type: ignore[import]
from services.profile_service import ProfileService


router = APIRouter(
    prefix="/api",
    tags=["Profiler"]
)

profile_service = ProfileService()


@router.get("/profile")
def profile_dataset():

    return profile_service.profile_dataset()