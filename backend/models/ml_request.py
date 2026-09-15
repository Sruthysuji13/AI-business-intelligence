from pydantic import BaseModel # type: ignore


class MLRecommendationRequest(BaseModel):

    target_column: str | None = None

    problem_type: str | None = None

    test_size: float = 0.2

    random_state: int = 42