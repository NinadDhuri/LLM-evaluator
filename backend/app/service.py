import os
from typing import List
from dotenv import load_dotenv
from .llm_provider import LLMProvider, MockLLMProvider, OpenAILLMProvider, AnthropicLLMProvider
from .models import EvaluateResponse

load_dotenv()

class EvaluationService:
    def __init__(self):
        self.providers: List[LLMProvider] = []
        self._initialize_providers()

    def _initialize_providers(self):
        # Always add Mock provider for baseline/testing
        # self.providers.append(MockLLMProvider())

        # Check for OpenAI Key
        openai_key = os.getenv("OPENAI_API_KEY")
        if openai_key:
            self.providers.append(OpenAILLMProvider(api_key=openai_key))

        # Check for Anthropic Key
        anthropic_key = os.getenv("ANTHROPIC_API_KEY")
        if anthropic_key:
            self.providers.append(AnthropicLLMProvider(api_key=anthropic_key))

        # If no real providers are available, fall back to Mock
        if not self.providers:
            print("No API keys found. Using Mock Provider.")
            self.providers.append(MockLLMProvider())

    def evaluate_hobby(self, hobby_description: str) -> List[EvaluateResponse]:
        results = []
        for provider in self.providers:
            try:
                # In a real app, we might want to run these concurrently
                result = provider.generate_idea(hobby_description)
                results.append(result)
            except Exception as e:
                # Handle individual provider failure gracefully
                print(f"Provider {provider.__class__.__name__} failed: {e}")
                # We could append an error result here if we wanted to track failures in the output

        return results
