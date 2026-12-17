# LLM Security Lab

Tests chatbots for secret leakage and shows the results in a dashboard.
Stack: Python, FastAPI, pandas, scikit-learn, SQLite, FastAPI, Ollama.

## Run
```
python -m pip install -r requirements.txt
python -m uvicorn api:app
```
Open http://127.0.0.1:8000 (API docs: /docs). AI features need Ollama.

## Test
`python -m pytest`

## Limitations
- Demo mode uses scripted replies, so its numbers are not real measurements.
- The ML detector is trained on 32 made-up examples.
- Detects only exact, reversed, spaced or base64 secrets. A pass does not prove security.
