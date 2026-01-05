from typing import List
from src.core.schemas import ComparisonResult, ProviderResponse

class Normalizer:
    @staticmethod
    def compare(responses: List[ProviderResponse]) -> ComparisonResult:
        # Simple logic to determine "best" based on clarity + feasibility score
        # In a real app, this would be more complex or user-driven

        best_provider = None
        max_score = -1

        for resp in responses:
            if resp.parsed_idea:
                score = resp.parsed_idea.clarity_score + resp.parsed_idea.feasibility_score
                if score > max_score:
                    max_score = score
                    best_provider = resp.provider_name

        summary = f"Compared {len(responses)} providers. "
        if best_provider:
            summary += f"{best_provider} had the highest combined clarity and feasibility score."
        else:
            summary += "Could not determine a winner due to parsing errors."

        return ComparisonResult(
            responses=responses,
            best_performer=best_provider,
            summary=summary
        )
