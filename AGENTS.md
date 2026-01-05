# SparksDream LLM Evaluator Instructions

## Overview
This directory contains a backend service to evaluate LLMs on generating business ideas from hobbies.

## Setup
1.  Navigate to the `backend` directory (if not already there, the scripts handle paths from root).
2.  Install dependencies:
    ```bash
    pip install -r backend/requirements.txt
    ```

## Configuration
To use real LLMs, you must set environment variables. Create a `.env` file in the root or `backend` directory:

```bash
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=sk-ant-...
```

If no keys are provided, the system defaults to a **Mock Provider** which returns dummy data for demonstration purposes.

## Running the Comparison
To run the comparison script which executes the sample prompt against configured models:

```bash
export PYTHONPATH=$PYTHONPATH:$(pwd)/backend
python backend/compare_llms.py
```

Results will be saved to `comparison_output.json`.

## Running the API Server
To start the FastAPI server:

```bash
uvicorn backend.app.main:app --reload
```

Then visit `http://127.0.0.1:8000/docs` to test the `/evaluate` endpoint.
