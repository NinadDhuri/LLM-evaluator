from typing import List, Optional
from pydantic import BaseModel, Field

class Market(BaseModel):
    name: str = Field(..., description="Name of the target market")
    description: str = Field(..., description="Brief description of why this market is suitable")

class TestStrategy(BaseModel):
    method: str = Field(..., description="The method to test the business idea")
    description: str = Field(..., description="How to execute this test with low risk")

class Skill(BaseModel):
    name: str = Field(..., description="The skill to learn")
    reason: str = Field(..., description="Why this skill improves income potential")

class BusinessIdea(BaseModel):
    hobby: str = Field(..., description="The original hobby")
    target_markets: List[Market] = Field(..., min_length=5, max_length=5, description="Five alternative target markets")
    test_strategies: List[TestStrategy] = Field(..., min_length=3, max_length=3, description="Three low-risk ways to test feasibility")
    recommended_skill: Skill = Field(..., description="One skill to focus on learning")

class EvaluateRequest(BaseModel):
    hobby_description: str = Field(..., description="Description of the hobby and current situation")

class EvaluateResponse(BaseModel):
    model_name: str
    provider: str
    response: BusinessIdea
    raw_response: Optional[str] = None
    execution_time_ms: float
    cost_estimate_usd: Optional[float] = None
