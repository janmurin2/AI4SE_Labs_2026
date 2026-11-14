"""Turn repository chunks into dense vectors (Task 3).

TF-IDF over code-aware tokens, reduced with LSA (TruncatedSVD) to a dense vector,
then L2-normalized so that cosine similarity is a plain dot product.

Usage: python embed_chunks.py [chunks_file] [output_dir]
"""

import json
import re
import sys
from pathlib import Path

import joblib
import numpy as np
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import Normalizer

DIMENSIONS = 256
MIN_DF = 2
PY_KEYWORDS = {
    "def", "class", "self", "return", "import", "from", "none", "true", "false",
    "elif", "else", "pass", "raise", "try", "except", "with", "as", "lambda", "yield",
}
STOP_WORDS = list(ENGLISH_STOP_WORDS | PY_KEYWORDS)
DEFAULT_CHUNKS = Path(__file__).resolve().parents[1] / "Task_2" / "chunks.jsonl"
DEFAULT_OUTPUT = Path(__file__).resolve().parent

IDENTIFIER_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
CAMEL_PART_RE = re.compile(r"[A-Z]+(?=[A-Z][a-z])|[A-Z]?[a-z]+|[A-Z]+|\d+")


def tokenize(text):
    """Split identifiers into lowercase words: ``stock_report`` -> stock, report, stock_report."""
    tokens = []
    for identifier in IDENTIFIER_RE.findall(text):
        tokens.append(identifier.lower())
        for word in identifier.split("_"):
            tokens.extend(part.lower() for part in CAMEL_PART_RE.findall(word))
    return tokens


def chunk_to_text(chunk):
    """Contextual header plus source, so a natural-language task can match the chunk's location and purpose."""
    header = " | ".join(part for part in (chunk["file"], chunk["scope"], chunk["docstring"]) if part)
    return f"{header}\n{chunk['text']}"


def build_embedder():
    return make_pipeline(
        TfidfVectorizer(tokenizer=tokenize, token_pattern=None, lowercase=False,
                        sublinear_tf=True, min_df=MIN_DF, stop_words=STOP_WORDS),
        TruncatedSVD(n_components=DIMENSIONS, random_state=0),
        Normalizer(copy=False),
    )


def embed_text(embedder, text):
    """Embed a single text (chunk or task description) with a fitted embedder."""
    return embedder.transform([text])[0].astype(np.float32)


def main():
    chunks_file = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else DEFAULT_CHUNKS
    output_dir = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else DEFAULT_OUTPUT

    with chunks_file.open(encoding="utf-8") as fh:
        chunks = [json.loads(line) for line in fh]
    texts = [chunk_to_text(chunk) for chunk in chunks]

    embedder = build_embedder()
    vectors = embedder.fit_transform(texts).astype(np.float32)
    n_features = len(embedder.steps[0][1].vocabulary_)

    ids = np.array([chunk["id"] for chunk in chunks])
    np.savez(output_dir / "chunk_embeddings.npz", ids=ids, vectors=vectors)
    joblib.dump(embedder, output_dir / "embedder.joblib")

    svd = embedder.steps[1][1]
    print(f"Chunks embedded: {len(chunks)}")
    print(f"TF-IDF vocabulary size: {n_features}")
    print(f"Vector shape: {vectors.shape}")
    print(f"Explained variance (LSA): {svd.explained_variance_ratio_.sum():.3f}")
    print(f"Saved: {output_dir / 'chunk_embeddings.npz'}")
    print(f"Saved: {output_dir / 'embedder.joblib'}")


if __name__ == "__main__":
    # Run through the importable module name so pickled objects reference embed_chunks.tokenize, not __main__.
    import embed_chunks
    embed_chunks.main()
