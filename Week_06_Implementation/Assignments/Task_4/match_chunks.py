"""Match a task description against the stored chunk embeddings (Task 4).

Brute-force cosine similarity over the L2-normalized vectors from Task 3,
returning the top n chunks. The --eval mode checks recall on missing_code.json,
using each method's docstring as the query.

Usage:
  python match_chunks.py "task description" [-n 5]
  python match_chunks.py --eval
"""

import argparse
import json
import sys
from pathlib import Path

import joblib
import numpy as np

ASSIGNMENTS = Path(__file__).resolve().parents[1]
TASK2_CHUNKS = ASSIGNMENTS / "Task_2" / "chunks.jsonl"
TASK3_DIR = ASSIGNMENTS / "Task_3"
EVAL_FILE = ASSIGNMENTS / "missing_code.json"
EVAL_CUTOFFS = (5, 10)

# The pickled embedder references embed_chunks.tokenize, so Task 3 must be importable.
sys.path.insert(0, str(TASK3_DIR))
from embed_chunks import embed_text  # noqa: E402


class ChunkMatcher:
    def __init__(self):
        data = np.load(TASK3_DIR / "chunk_embeddings.npz")
        self.vectors = data["vectors"]
        self.embedder = joblib.load(TASK3_DIR / "embedder.joblib")
        with TASK2_CHUNKS.open(encoding="utf-8") as fh:
            self.chunks = [json.loads(line) for line in fh]
        if not np.array_equal(data["ids"], [chunk["id"] for chunk in self.chunks]):
            raise ValueError("chunk_embeddings.npz rows do not match chunks.jsonl; rerun Task 3")

    def search(self, query, n=5):
        """Return the n most similar chunks as (score, chunk) pairs, best first."""
        q = embed_text(self.embedder, query)
        scores = self.vectors @ q
        top = np.argpartition(-scores, n - 1)[:n]
        top = top[np.argsort(-scores[top])]
        return [(float(scores[i]), self.chunks[i]) for i in top]


def evaluate(matcher):
    entries = json.loads(EVAL_FILE.read_text(encoding="utf-8"))
    max_n = max(EVAL_CUTOFFS)
    hits = {n: 0 for n in EVAL_CUTOFFS}
    for entry in entries:
        query = entry["docstring"].strip().removeprefix('"""').removesuffix('"""').strip()
        target = f"{entry['class']}.{entry['method']}"
        results = matcher.search(query, max_n)
        rank = next((i for i, (_, chunk) in enumerate(results)
                     if chunk["file"] == entry["file"] and chunk["scope"] == target), None)
        for n in EVAL_CUTOFFS:
            if rank is not None and rank < n:
                hits[n] += 1
        print(f"{target:35s} rank: {'not in top ' + str(max_n) if rank is None else rank + 1}")
    for n in EVAL_CUTOFFS:
        print(f"recall@{n}: {hits[n]}/{len(entries)} = {hits[n] / len(entries):.2f}")


def main():
    parser = argparse.ArgumentParser(description="Match a task description to repository chunks.")
    parser.add_argument("task", nargs="?", help="task description to match")
    parser.add_argument("-n", type=int, default=5, help="number of chunks to return (default 5)")
    parser.add_argument("--eval", action="store_true", help="measure recall on missing_code.json")
    args = parser.parse_args()

    matcher = ChunkMatcher()
    if args.eval:
        evaluate(matcher)
    elif args.task:
        for score, chunk in matcher.search(args.task, args.n):
            print(f"{score:.3f}  {chunk['id']}  {chunk['scope']}")
    else:
        parser.error("give a task description or use --eval")


if __name__ == "__main__":
    main()
