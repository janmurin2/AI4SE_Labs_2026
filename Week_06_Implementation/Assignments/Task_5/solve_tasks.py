"""Solve the missing_code.json tasks with the RAG pipeline (Task 5).

For each entry: retrieve the top 5 chunks for the task, ask an LLM for the method,
and write the method body into the target file in place of the stub.

Usage:
  python solve_tasks.py --dry-run          # print prompts, call nothing, write nothing
  python solve_tasks.py [--model gpt-5-mini]
"""

import argparse
import ast
import json
import sys
import textwrap
from datetime import datetime
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

TASK_DIR = Path(__file__).resolve().parent
ASSIGNMENTS = TASK_DIR.parent
REPO_ROOT = ASSIGNMENTS.parents[1] / "AI4SE_Playground"
EVAL_FILE = ASSIGNMENTS / "missing_code.json"
RUN_LOG = TASK_DIR / "run_log.jsonl"
ALLOWED_MODELS = {
    "gpt-6-luna", "gpt-5.6-luna", "gpt-5.4-nano", "gpt-5-nano",
    "gpt-5-mini", "gpt-4.1-nano", "gpt-4o-mini",
}
DEFAULT_MODEL = "gpt-5-mini"
CONTEXT_CHUNKS = 5

# Match_chunks lives in Task 4; importing it also makes the Task 3 embedder loadable.
sys.path.insert(0, str(ASSIGNMENTS / "Task_4"))
from match_chunks import ChunkMatcher  # noqa: E402

SYSTEM_PROMPT = (
    "You implement one Python method in an existing repository. "
    "Return only the complete method definition, starting with its def line, including its docstring. "
    "Keep the signature unchanged. Do not use markdown fences or explanations."
)


def first_line(node):
    decorators = getattr(node, "decorator_list", None)
    if decorators:
        return min(node.lineno, *(d.lineno for d in decorators))
    return node.lineno


def find_method(tree, class_name, method_name):
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and node.name == class_name:
            for item in node.body:
                if isinstance(item, ast.FunctionDef) and item.name == method_name:
                    return node, item
    return None, None


def clean_docstring(docstring):
    return docstring.strip().removeprefix('"""').removesuffix('"""').strip()


def build_prompt(entry, stub_source, class_header, chunks):
    context = "\n\n".join(f"# {c['id']} ({c['scope']})\n{c['text']}" for c in chunks)
    return (
        f"File: {entry['file']}\n"
        f"Class: {entry['class']}\n"
        f"Class header: {class_header}\n\n"
        f"Method to implement (current stub):\n{stub_source}\n\n"
        f"What the method must do: {clean_docstring(entry['docstring'])}\n\n"
        f"Relevant repository code:\n{context}"
    )


def retrieve_context(matcher, entry, task_text):
    """Top chunks for the task, leaving out the stub being implemented."""
    target_scope = f"{entry['class']}.{entry['method']}"
    results = matcher.search(task_text, CONTEXT_CHUNKS + 1)
    return [chunk for _, chunk in results
            if not (chunk["file"] == entry["file"] and chunk["scope"] == target_scope)][:CONTEXT_CHUNKS]


def extract_method(text, method_name):
    """Strip markdown fences, dedent, and check the reply is one function with the expected name."""
    lines = [line for line in text.splitlines() if not line.strip().startswith("```")]
    code = textwrap.dedent("\n".join(lines)).strip("\n")
    tree = ast.parse(code)
    if len(tree.body) != 1 or not isinstance(tree.body[0], ast.FunctionDef) or tree.body[0].name != method_name:
        raise ValueError(f"reply is not a single method named {method_name}")
    return code


def replace_method(path, class_name, method_name, new_code):
    source = path.read_text(encoding="utf-8")
    lines = source.splitlines()
    tree = ast.parse(source)
    _, item = find_method(tree, class_name, method_name)
    indent = " " * item.col_offset
    new_lines = [indent + line if line.strip() else "" for line in new_code.splitlines()]
    start, end = first_line(item) - 1, item.end_lineno
    updated = lines[:start] + new_lines + lines[end:]
    new_source = "\n".join(updated) + "\n"
    ast.parse(new_source)  # refuse to write a file that no longer parses
    path.write_text(new_source, encoding="utf-8")


def log(record):
    with RUN_LOG.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")


def main():
    parser = argparse.ArgumentParser(description="Solve missing_code.json tasks with the RAG pipeline.")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--dry-run", action="store_true", help="print prompts only; no API call, no writes")
    args = parser.parse_args()

    if args.model not in ALLOWED_MODELS:
        parser.error(f"model must be one of: {', '.join(sorted(ALLOWED_MODELS))}")

    load_dotenv(TASK_DIR / ".env")
    client = None if args.dry_run else OpenAI()
    matcher = ChunkMatcher()
    entries = json.loads(EVAL_FILE.read_text(encoding="utf-8"))

    for entry in entries:
        target_name = f"{entry['class']}.{entry['method']}"
        path = REPO_ROOT / entry["file"]
        source = path.read_text(encoding="utf-8")
        class_node, stub = find_method(ast.parse(source), entry["class"], entry["method"])
        if stub is None:
            print(f"SKIP {target_name}: stub not found in {entry['file']}")
            log({"time": datetime.now().isoformat(), "target": target_name, "status": "stub_not_found"})
            continue

        stub_source = "\n".join(source.splitlines()[first_line(stub) - 1:stub.end_lineno])
        class_header = source.splitlines()[class_node.lineno - 1].strip()
        task_text = f"{target_name} in {entry['file']}: {clean_docstring(entry['docstring'])}"
        chunks = retrieve_context(matcher, entry, task_text)
        prompt = build_prompt(entry, stub_source, class_header, chunks)

        if args.dry_run:
            print(f"=== {target_name} ===\n{prompt}\n")
            continue

        try:
            response = client.chat.completions.create(
                model=args.model,
                messages=[{"role": "system", "content": SYSTEM_PROMPT},
                          {"role": "user", "content": prompt}],
                max_completion_tokens=2000,
            )
            code = extract_method(response.choices[0].message.content or "", entry["method"])
            replace_method(path, entry["class"], entry["method"], code)
            status = "written"
        except Exception as exc:  # keep going; the report lists every failure
            status = f"error: {type(exc).__name__}: {exc}"

        print(f"{target_name}: {status}")
        log({"time": datetime.now().isoformat(), "target": target_name, "model": args.model,
             "context": [c["id"] for c in chunks], "status": status})


if __name__ == "__main__":
    main()
