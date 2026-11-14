"""Split a Python repository into chunks for the RAG tool (Task 2).

Usage: python chunk_repo.py [repo_root] [output_file]
"""

import ast
import json
import sys
from pathlib import Path

MAX_LINES = 80
OVERLAP = 10
SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", ".pytest_cache"}
DEFAULT_REPO = Path(__file__).resolve().parents[3] / "AI4SE_Playground"
DEFAULT_OUTPUT = Path(__file__).resolve().parent / "chunks.jsonl"
DEF_TYPES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)


def iter_python_files(root):
    for path in sorted(root.rglob("*.py")):
        if not SKIP_DIRS.intersection(path.relative_to(root).parts):
            yield path


def kind_of(rel):
    return "test" if "tests" in rel.parts or rel.name.startswith("test_") else "package"


def first_line(node):
    decorators = getattr(node, "decorator_list", None)
    if decorators:
        return min(node.lineno, *(d.lineno for d in decorators))
    return node.lineno


def split_windows(start, end):
    """Yield (part, start, end); part is None when the range fits in one chunk."""
    if end - start + 1 <= MAX_LINES:
        yield None, start, end
        return
    step = MAX_LINES - OVERLAP
    part, s = 0, start
    while True:
        e = min(s + MAX_LINES - 1, end)
        yield part, s, e
        if e == end:
            break
        s += step
        part += 1


def emit(chunks, rel, lines, scope, start, end, docstring=None, context=None):
    for part, s, e in split_windows(start, end):
        chunks.append({
            "id": f"{rel.as_posix()}:{s}-{e}" if part is None else f"{rel.as_posix()}:{s}-{e}#part{part}",
            "file": rel.as_posix(),
            "kind": kind_of(rel),
            "scope": scope,
            "start_line": s,
            "end_line": e,
            "docstring": docstring,
            "context": context,
            "part": part,
            "text": "\n".join(lines[s - 1:e]),
        })


def module_level_groups(tree):
    """Group consecutive top-level statements that are not defs or classes."""
    group = None
    for node in tree.body:
        if isinstance(node, DEF_TYPES):
            if group:
                yield group
            group = None
            continue
        if group is None:
            group = [first_line(node), node.end_lineno]
        else:
            group[1] = node.end_lineno
    if group:
        yield group


def chunk_file(path, root):
    rel = path.relative_to(root)
    source = path.read_text(encoding="utf-8")
    lines = source.splitlines()
    tree = ast.parse(source, filename=str(path))
    chunks = []

    for start, end in module_level_groups(tree):
        emit(chunks, rel, lines, "<module>", start, end)

    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            emit(chunks, rel, lines, node.name, first_line(node), node.end_lineno, ast.get_docstring(node))
        elif isinstance(node, ast.ClassDef):
            context = lines[node.lineno - 1].strip()
            class_doc = ast.get_docstring(node)
            if class_doc:
                context += "\n" + class_doc
            methods = [m for m in node.body if isinstance(m, (ast.FunctionDef, ast.AsyncFunctionDef))]
            # Class-level code before the first method (attributes, docstring) gets its own chunk.
            header_end = first_line(methods[0]) - 1 if methods else node.end_lineno
            if header_end > node.lineno:
                emit(chunks, rel, lines, node.name, first_line(node), header_end, class_doc, None)
            for method in methods:
                emit(chunks, rel, lines, f"{node.name}.{method.name}", first_line(method),
                     method.end_lineno, ast.get_docstring(method), context)

    return chunks


def main():
    repo = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else DEFAULT_REPO
    output = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else DEFAULT_OUTPUT

    all_chunks = []
    files = 0
    for path in iter_python_files(repo):
        try:
            all_chunks.extend(chunk_file(path, repo))
            files += 1
        except SyntaxError as exc:
            print(f"SKIPPED {path.relative_to(repo).as_posix()}: {exc}")

    with output.open("w", encoding="utf-8") as fh:
        for chunk in all_chunks:
            fh.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    by_kind = {}
    for chunk in all_chunks:
        by_kind[chunk["kind"]] = by_kind.get(chunk["kind"], 0) + 1
    largest = max(all_chunks, key=lambda c: c["end_line"] - c["start_line"])
    print(f"Repository: {repo}")
    print(f"Python files chunked: {files}")
    print(f"Chunks written: {len(all_chunks)} {by_kind}")
    print(f"Largest chunk: {largest['id']} ({largest['end_line'] - largest['start_line'] + 1} lines)")
    print(f"Output: {output}")


if __name__ == "__main__":
    main()
