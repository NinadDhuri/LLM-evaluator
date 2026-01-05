from fastapi import FastAPI
from src.core.evaluator import Evaluator
from src.core.schemas import ComparisonResult
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Hobby to Business Evaluator")
evaluator = Evaluator()

@app.post("/evaluate", response_model=ComparisonResult)
async def evaluate_hobby_ideas():
    """
    Triggers the evaluation process across multiple LLM providers.
    Returns a comparison of the results.
    """
    result = await evaluator.run_evaluation()
    return result

@app.get("/")
async def root():
    return {"message": "Hobby to Business Evaluator API is running. POST /evaluate to start."}
