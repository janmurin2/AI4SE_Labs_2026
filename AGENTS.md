# AGENTS.md

Student solutions for the AI4SE 2026 course labs. Fork of `upstream` (Neltharion59/AI4SE_Labs_2026), which publishes new weekly assignments.

## Layout

- `Week_XX_<Topic>/` – one folder per week; assignment in `Task_N.md`, solution next to it. Some weeks have their own `AGENTS.md` with run instructions.
- `AI4SE_Playground/` – cloned sample Python package with tests (target codebase for Week 06).
- `Assessments/` – assessments of submitted work.

## Conventions

- Read `Task_N.md` first and deliver exactly its OUTPUT; keep each task's files in its own folder.
- Reports are in **Slovak**, short and factual; code and comments in English.
- Week 08: explain how to do things rather than doing them, unless asked.

## Environment

- Windows 11, PowerShell, Python 3.11 in repo-root `.venv`.
- LLM scripts use the OpenAI API with the key in a per-task `.env` – never print, copy or commit it.
- Prefer cheap models (`gpt-5-mini`); add `--dry-run` to scripts that make paid API calls.
