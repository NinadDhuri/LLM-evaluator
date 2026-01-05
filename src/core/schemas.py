from pydantic import BaseModel
from typing import List, Optional

class BusinessIdea(BaseModel):
    idea_name: str
    target_markets: List[str]
    low_risk_tests: List[str]
    skill_to_learn: str
    clarity_score: int  # 1-10
    feasibility_score: int  # 1-10
    next_steps: str

class ProviderResponse(BaseModel):
    provider_name: str
    raw_response: str
    parsed_idea: Optional[BusinessIdea] = None
    error: Optional[str] = None
    latency_ms: float

class ComparisonResult(BaseModel):
    responses: List[ProviderResponse]
    best_performer: Optional[str] = None
    summary: str
