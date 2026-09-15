from pydantic import BaseModel # type: ignore


class PipelineRequest(BaseModel):

    pipeline_id: str