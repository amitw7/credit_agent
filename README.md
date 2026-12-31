# Credit Agent (learning demo)

Two small LangGraph examples for a credit limit review, built with AI assistance.

- `agent.py`: a rule-based workflow with conditional routing (no AI model).
- `agent2.py`: an agent in which a local Llama 3.2 model calls a scoring tool.

## Run

    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    python3 agent.py

For `agent2.py`, install Ollama and run `ollama pull llama3.2` first.

## Limits

Inputs and rules are invented. This is not any lender's policy and not an ML model.
The model's wording can add points the tool did not check, so rely on the tool's result.
