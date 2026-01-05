import asyncio
from typing import List
from src.core.prompts import HOBBY_PROMPT
from src.core.schemas import ComparisonResult
from src.core.normalizer import Normalizer
from src.providers.openai import OpenAIProvider
from src.providers.anthropic import AnthropicProvider

class Evaluator:
    def __init__(self):
        self.providers = [
            OpenAIProvider(),
            AnthropicProvider()
        ]
        self.normalizer = Normalizer()

    async def run_evaluation(self) -> ComparisonResult:
        # Run all providers concurrently
        tasks = [provider.evaluate(HOBBY_PROMPT) for provider in self.providers]
        responses = await asyncio.gather(*tasks)

        # Compare results
        result = self.normalizer.compare(responses)
        return result
