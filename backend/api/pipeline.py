from fastapi import APIRouter # type: ignore

from models.pipeline_request import PipelineRequest

from services.pipeline_service import PipelineService


router = APIRouter(

    prefix="/api/pipeline",

    tags=["Pipeline"]

)

pipeline_service = PipelineService()


@router.post("/apply")
def apply_pipeline(request: PipelineRequest):

    return pipeline_service.apply_pipeline(

        request.pipeline_id

    )