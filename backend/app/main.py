from fastapi import FastAPI, HTTPException
from typing import List
from .models import EvaluateRequest, EvaluateResponse
from .service import EvaluationService

app = FastAPI(title="SparksDream LLM Evaluator", version="1.0.0")
service = EvaluationService()

@app.post("/evaluate", response_model=List[EvaluateResponse])
async def evaluate_hobby(request: EvaluateRequest):
    """
    Evaluates a hobby using configured LLMs and suggests business ideas.
    """
    if not request.hobby_description:
        raise HTTPException(status_code=400, detail="Hobby description cannot be empty")

    results = service.evaluate_hobby(request.hobby_description)

    if not results:
        raise HTTPException(status_code=500, detail="No results generated from any provider.")

    return results

@app.get("/health")
async def health_check():
    return {"status": "ok", "providers_loaded": len(service.providers)}
