import json
import os
import sys
from app.service import EvaluationService
from app.models import EvaluateResponse

# Sample Prompt from Task
SAMPLE_PROMPT = """A college student enjoys graphic design and makes posters for college events. They are unsure whether this can
become a reliable income source. Suggest:
● Five alternative target markets
● Three low-risk ways to test if this can become a business
● One skill they should focus on learning next to improve their income potential.
Write as if advising someone with limited capital and high uncertainty."""

def main():
    print("Initializing Evaluation Service...")
    service = EvaluationService()

    print(f"Loaded Providers: {[p.provider_name for p in service.providers]}")

    print("\nRunning evaluation on sample prompt...")
    results = service.evaluate_hobby(SAMPLE_PROMPT)

    output_data = []
    for res in results:
        # Convert Pydantic model to dict
        res_dict = res.model_dump()
        output_data.append(res_dict)

        print(f"\n--- Result from {res.provider} ({res.model_name}) ---")
        print(f"Execution Time: {res.execution_time_ms:.2f}ms")
        print(f"Cost Estimate: ${res.cost_estimate_usd:.6f}")
        print(f"Skill Recommended: {res.response.recommended_skill.name}")

    # Save to file
    output_file = "comparison_output.json"
    with open(output_file, "w") as f:
        json.dump(output_data, f, indent=2)

    print(f"\nFull comparison results saved to {output_file}")

if __name__ == "__main__":
    # Ensure backend is in path
    sys.path.append(os.path.join(os.getcwd(), "backend"))
    main()
