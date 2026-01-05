# Hobby to Business Idea Evaluator

This is a backend prototype designed to evaluate how different LLM providers (OpenAI, Anthropic) perform in reimagining hobbies as small business ideas.

## Features

- **Execution Layer**: Integrates with OpenAI and Anthropic APIs to send a structured prompt.
- **Mock Fallback**: If API keys are not present, the system gracefully falls back to robust mock responses, allowing for testing and demonstration without costs or credentials.
- **Comparison Logic**: Normalizes responses into a common schema (`BusinessIdea`) and compares them based on clarity and feasibility scores.
- **Structured Output**: Returns a JSON comparison result.

## Architecture

- `src/app.py`: FastAPI entry point.
- `src/providers/`: implementations for OpenAI and Anthropic.
- `src/core/evaluator.py`: Orchestrates the calls to providers.
- `src/core/normalizer.py`: Handles comparison logic.
- `src/core/schemas.py`: Pydantic models for type safety.

## Getting Started

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set Environment Variables (Optional)**:
   Create a `.env` file or export variables. If skipped, mock data will be used.
   ```bash
   export OPENAI_API_KEY="sk-..."
   export ANTHROPIC_API_KEY="sk-..."
   ```

3. **Run the Server**:
   ```bash
   uvicorn src.app:app --reload
   ```

4. **Trigger Evaluation**:
   ```bash
   curl -X POST http://localhost:8000/evaluate
   ```

## Methodology

The application sends a standardized prompt to each provider asking for a business idea based on "graphic design for college events". The prompt requests a JSON response.

The system then:
1.  Parses the JSON response from each LLM.
2.  Validates it against the `BusinessIdea` schema.
3.  Calculates a simple score (Clarity + Feasibility).
4.  Identifies the "best" performer based on this score.
5.  Returns all data for frontend display or further analysis.

## Trade-offs & Assumptions

-   **Prompt Engineering**: We assume the models obey the JSON constraint. In production, we would use more robust parsing (e.g., `instructor` library) or retry logic.
-   **Scoring**: The scoring is currently based on the model's *self-reported* scores (if requested in prompt) or simulated in mocks. A real evaluation might require a human-in-the-loop or a third "Judge" LLM to score the outputs.
-   **Scalability**: The current implementation uses `asyncio.gather` for concurrency, which is good for I/O bound tasks. For high scale, a task queue (Celery/Redis) would be better to handle rate limits and long-running generations.
