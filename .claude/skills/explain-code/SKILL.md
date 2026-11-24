---
name: explain-code
description: Explains a given Python file, class or function in Slovak - its purpose, inputs/outputs and one example call. Use when the user asks to explain, describe or "vysvetli" a piece of Python code in this repository.
---
# Explain code

1. Read the file (or the named class/function) the user points to. If only a name is given, find it with Grep first.
2. Do not edit any files and do not run the code.
3. Answer in Slovak, short, with these parts:
   - **Účel** – 1–2 sentences: what it does and why it exists.
   - **Vstupy / výstupy** – parameters with types, return value, raised exceptions, side effects (files, network, API calls).
   - **Ako to funguje** – max 5 bullet points following the code's main steps.
   - **Príklad** – one minimal example call in a Python code block, with the expected result.
4. Reference code locations as `path:line`. Keep code identifiers in English.
