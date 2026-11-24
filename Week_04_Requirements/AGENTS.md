# AGENTS.md – Week 04 Requirements

`Task_1/` is a LangGraph agent network that turns a document corpus (`data/corpus`) into one requirements specification. Details in `Task_1/README.md`.

- Setup: `cd Task_1; python -m pip install -r requirements.txt`; needs `OPENAI_API_KEY` in `Task_1/.env`.
- Run: `python main.py --input data/corpus --output output/requirements.md [--max-iterations 3]`
- Code: `graph.py` (wiring), `nodes.py` (node logic), `prompts.py` (system prompts), `schemas.py` (Pydantic output models), `config.py` (models per node, overridable by env vars).
- `output/` holds generated artifacts – regenerate rather than hand-edit. A full run makes many paid API calls.
