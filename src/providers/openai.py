import os
import json
import time
from src.providers.base import LLMProvider
from src.core.schemas import ProviderResponse, BusinessIdea
from src.utils.mock_data import OPENAI_MOCK_RESPONSE
from openai import AsyncOpenAI

class OpenAIProvider(LLMProvider):
    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        if self.api_key:
            self.client = AsyncOpenAI(api_key=self.api_key)
        else:
            self.client = None

    async def evaluate(self, prompt: str) -> ProviderResponse:
        start_time = time.time()

        if self.client:
            try:
                response = await self.client.chat.completions.create(
                    model="gpt-3.5-turbo",
                    messages=[{"role": "user", "content": prompt}],
                    response_format={"type": "json_object"}
                )
                raw_content = response.choices[0].message.content
                latency = (time.time() - start_time) * 1000

                try:
                    data = json.loads(raw_content)
                    idea = BusinessIdea(**data)
                    return ProviderResponse(
                        provider_name="OpenAI",
                        raw_response=raw_content,
                        parsed_idea=idea,
                        latency_ms=latency
                    )
                except Exception as e:
                    return ProviderResponse(
                        provider_name="OpenAI",
                        raw_response=raw_content,
                        error=f"Parsing error: {str(e)}",
                        latency_ms=latency
                    )
            except Exception as e:
                return ProviderResponse(
                    provider_name="OpenAI",
                    raw_response="",
                    error=f"API error: {str(e)}",
                    latency_ms=(time.time() - start_time) * 1000
                )
        else:
            # Mock behavior
            time.sleep(0.5) # Simulate latency
            latency = (time.time() - start_time) * 1000
            idea = BusinessIdea(**OPENAI_MOCK_RESPONSE)
            return ProviderResponse(
                provider_name="OpenAI",
                raw_response=json.dumps(OPENAI_MOCK_RESPONSE),
                parsed_idea=idea,
                latency_ms=latency
            )
