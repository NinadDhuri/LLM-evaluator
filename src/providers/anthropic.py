import os
import json
import time
from src.providers.base import LLMProvider
from src.core.schemas import ProviderResponse, BusinessIdea
from src.utils.mock_data import ANTHROPIC_MOCK_RESPONSE
from anthropic import AsyncAnthropic

class AnthropicProvider(LLMProvider):
    def __init__(self):
        self.api_key = os.getenv("ANTHROPIC_API_KEY")
        if self.api_key:
            self.client = AsyncAnthropic(api_key=self.api_key)
        else:
            self.client = None

    async def evaluate(self, prompt: str) -> ProviderResponse:
        start_time = time.time()

        if self.client:
            try:
                response = await self.client.messages.create(
                    model="claude-3-opus-20240229",
                    max_tokens=1024,
                    messages=[{"role": "user", "content": prompt}]
                )
                raw_content = response.content[0].text
                latency = (time.time() - start_time) * 1000

                try:
                    # Anthropic doesn't enforce JSON mode as strictly as OpenAI, so we might need to extract JSON
                    # For this prototype, we assume the prompt is strong enough.
                    # A robust implementation would use a parser/regex.
                    data = json.loads(raw_content)
                    idea = BusinessIdea(**data)
                    return ProviderResponse(
                        provider_name="Anthropic",
                        raw_response=raw_content,
                        parsed_idea=idea,
                        latency_ms=latency
                    )
                except Exception as e:
                     return ProviderResponse(
                        provider_name="Anthropic",
                        raw_response=raw_content,
                        error=f"Parsing error: {str(e)}",
                        latency_ms=latency
                    )

            except Exception as e:
                return ProviderResponse(
                    provider_name="Anthropic",
                    raw_response="",
                    error=f"API error: {str(e)}",
                    latency_ms=(time.time() - start_time) * 1000
                )
        else:
            # Mock behavior
            time.sleep(0.7) # Simulate latency
            latency = (time.time() - start_time) * 1000
            idea = BusinessIdea(**ANTHROPIC_MOCK_RESPONSE)
            return ProviderResponse(
                provider_name="Anthropic",
                raw_response=json.dumps(ANTHROPIC_MOCK_RESPONSE),
                parsed_idea=idea,
                latency_ms=latency
            )
