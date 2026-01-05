from abc import ABC, abstractmethod
import time
import json
import os
from typing import Dict, Any, Optional
from openai import OpenAI, OpenAIError
from anthropic import Anthropic, AnthropicError
from .models import BusinessIdea, Market, TestStrategy, Skill, EvaluateResponse

class LLMProvider(ABC):
    @abstractmethod
    def generate_idea(self, hobby_description: str) -> EvaluateResponse:
        pass

    def _construct_prompt(self, hobby_description: str) -> str:
        return f"""
        Analyze the following hobbyist situation and suggest a business plan:
        "{hobby_description}"

        Suggest:
        1. Five alternative target markets.
        2. Three low-risk ways to test if this can become a business.
        3. One skill they should focus on learning next to improve their income potential.

        Write as if advising someone with limited capital and high uncertainty.

        IMPORTANT: Return the response ONLY as a VALID JSON object with the following structure:
        {{
            "target_markets": [
                {{"name": "...", "description": "..."}},
                ... (5 items)
            ],
            "test_strategies": [
                {{"method": "...", "description": "..."}},
                ... (3 items)
            ],
            "recommended_skill": {{
                "name": "...",
                "reason": "..."
            }}
        }}
        Do not include markdown formatting (like ```json). Just the raw JSON string.
        """

class MockLLMProvider(LLMProvider):
    def __init__(self):
        self.model_name = "mock-model-v1"
        self.provider_name = "MockProvider"

    def generate_idea(self, hobby_description: str) -> EvaluateResponse:
        start_time = time.time()

        # Simulate latency
        time.sleep(0.5)

        # logical mock response
        mock_data = {
            "target_markets": [
                {"name": "Local Small Businesses", "description": "Small cafes or shops needing event posters."},
                {"name": "Student Organizations", "description": "Clubs needing promotional materials."},
                {"name": "Online Freelance Platforms", "description": "Fiverr or Upwork clients looking for cheap design."},
                {"name": "Non-profits/Charities", "description": "Organizations that need help but have low budgets."},
                {"name": "Personalized Gifts", "description": "Custom posters for birthdays or anniversaries."}
            ],
            "test_strategies": [
                {"method": "Social Media Showcase", "description": "Post designs on Instagram/TikTok to gauge interest."},
                {"method": "Free Samples", "description": "Offer first poster free to a few clients in exchange for testimonials."},
                {"method": "Print-on-Demand", "description": "Upload designs to Redbubble to see if they sell without inventory."}
            ],
            "recommended_skill": {
                "name": "Digital Marketing",
                "reason": "To learn how to reach potential clients effectively."
            }
        }

        response_obj = BusinessIdea(
            hobby=hobby_description[:50] + "...",
            target_markets=[Market(**m) for m in mock_data["target_markets"]],
            test_strategies=[TestStrategy(**t) for t in mock_data["test_strategies"]],
            recommended_skill=Skill(**mock_data["recommended_skill"])
        )

        execution_time = (time.time() - start_time) * 1000

        return EvaluateResponse(
            model_name=self.model_name,
            provider=self.provider_name,
            response=response_obj,
            raw_response=json.dumps(mock_data),
            execution_time_ms=execution_time,
            cost_estimate_usd=0.0
        )

class OpenAILLMProvider(LLMProvider):
    def __init__(self, api_key: str, model: str = "gpt-4o-mini"):
        self.client = OpenAI(api_key=api_key)
        self.model = model
        self.provider_name = "OpenAI"

    def generate_idea(self, hobby_description: str) -> EvaluateResponse:
        start_time = time.time()
        prompt = self._construct_prompt(hobby_description)

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a helpful business consultant for early-stage entrepreneurs."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )

            content = response.choices[0].message.content
            # Clean up potential markdown formatting
            cleaned_content = content.replace("```json", "").replace("```", "").strip()

            data = json.loads(cleaned_content)

            response_obj = BusinessIdea(
                hobby=hobby_description[:50] + "...",
                target_markets=[Market(**m) for m in data["target_markets"]],
                test_strategies=[TestStrategy(**t) for t in data["test_strategies"]],
                recommended_skill=Skill(**data["recommended_skill"])
            )

            execution_time = (time.time() - start_time) * 1000

            # Rough cost estimation (very approximate)
            # Input tokens ~ 200, Output ~ 300.
            # gpt-4o-mini: $0.15/1M in, $0.60/1M out.
            # (200/1000000)*0.15 + (300/1000000)*0.60 = 0.00003 + 0.00018 = $0.00021
            cost = 0.00021

            return EvaluateResponse(
                model_name=self.model,
                provider=self.provider_name,
                response=response_obj,
                raw_response=content,
                execution_time_ms=execution_time,
                cost_estimate_usd=cost
            )

        except Exception as e:
            # In a real app, we might want to return a partial error response or raise
            raise RuntimeError(f"OpenAI Error: {str(e)}")

class AnthropicLLMProvider(LLMProvider):
    def __init__(self, api_key: str, model: str = "claude-3-5-sonnet-20241022"):
        self.client = Anthropic(api_key=api_key)
        self.model = model
        self.provider_name = "Anthropic"

    def generate_idea(self, hobby_description: str) -> EvaluateResponse:
        start_time = time.time()
        prompt = self._construct_prompt(hobby_description)

        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=1000,
                temperature=0.7,
                system="You are a helpful business consultant for early-stage entrepreneurs.",
                messages=[
                    {"role": "user", "content": prompt}
                ]
            )

            content = message.content[0].text
            cleaned_content = content.replace("```json", "").replace("```", "").strip()

            data = json.loads(cleaned_content)

            response_obj = BusinessIdea(
                hobby=hobby_description[:50] + "...",
                target_markets=[Market(**m) for m in data["target_markets"]],
                test_strategies=[TestStrategy(**t) for t in data["test_strategies"]],
                recommended_skill=Skill(**data["recommended_skill"])
            )

            execution_time = (time.time() - start_time) * 1000

            # Rough cost estimation
            # Claude 3.5 Sonnet: $3/1M in, $15/1M out
            # (200/1000000)*3 + (300/1000000)*15 = 0.0006 + 0.0045 = $0.0051
            cost = 0.0051

            return EvaluateResponse(
                model_name=self.model,
                provider=self.provider_name,
                response=response_obj,
                raw_response=content,
                execution_time_ms=execution_time,
                cost_estimate_usd=cost
            )

        except Exception as e:
             raise RuntimeError(f"Anthropic Error: {str(e)}")
