# AGENTS.md – Week 06 Implementation

RAG pipeline over `../AI4SE_Playground` that fills in the stubbed methods listed in `Assignments/missing_code.json`. Steps build on each other:

1. `Task_1` – cloning the playground repo (report only).
2. `Task_2/chunk_repo.py` – splits the playground code into `chunks.jsonl`.
3. `Task_3/embed_chunks.py` – embeds chunks → `chunk_embeddings.npz`, `embedder.joblib`.
4. `Task_4/match_chunks.py` – `ChunkMatcher`, retrieves the most relevant chunks for a query.
5. `Task_5/solve_tasks.py` – asks an LLM for each missing method and writes it into the playground. Use `--dry-run` first; a real run needs `OPENAI_API_KEY` in `Task_5/.env` and **modifies files in `AI4SE_Playground`**.

Check results with the playground tests: `cd ../AI4SE_Playground/playground; python -m pytest`.
