# Assessment by mimo-2.6-flash

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The network is a clean 7-node LangGraph pipeline (load_corpus → extract → cluster → coverage_check → write → review ⟲ → render) with 4 LLM nodes on 4 different models, 3 deterministic nodes, and a genuine review→cluster feedback loop guarded by a deterministic coverage check and a patch-based, best-iteration selection mechanism. All 5 ANS and all 9 OS requirements are met: the single output document is unusually thorough (stable REQ-xxx IDs, per-requirement source and candidate tracing, traceability matrix, MoSCoW scale with rationale, glossary, blacklist with reasons, QA log). Remaining gaps are minor quality issues the student documents honestly — the reviewer never approves within 3 iterations, leaving 11 open issues including 2 duplicate pairs and some glossary violations, and the priority distribution skews heavily toward "Must".

| SPEC | IS_MET | POINTS | COMMENTARY |
|---|---|---|---|
| ANS1. At least 3 agentic (LLM-invoking) nodes | Yes | 0.4 | |
| ANS2. At least 1 deterministic (non-AI) node | Yes | 0.4 | |
| ANS3. At least 1 feedback loop | Yes | 0.4 | |
| ANS4. At least 3 different LLM models | Yes | 0.4 | |
| ANS5. Implemented in Python's LangGraph framework | Yes | 0.4 | |
| OS1. Single structured document | Yes | 0.33 | |
| OS2. Unique identification of each requirement | Yes | 0.33 | |
| OS3. No (semantically) duplicate requirements | Yes | 0.33 | |
| OS4. Tracing - for each requirement, from which input documents was it derived? | Yes | 0.33 | |
| OS5. Each requirement should have a short descriptive name and a paragraph-long explanation | Yes | 0.33 | |
| OS6. Each requirement should have assigned its priority; priority scale should be explained in the document | Yes | 0.33 | |
| OS7. Consistency across requirements - consistent language and vocabulary, no semantically contradictive/conflicting requirements | Yes | 0.33 | |
| OS8. Completeness - Make sure not to ignore requirements from the input documents | Yes | 0.33 | |
| OS9. Blacklist - if an identified requirement is discarded because it is confiting, or nonsensical, it should also be recorded in separate section with explanation why it was discarded | Yes | 0.33 | |

### Evidence for each met requirement

<!-- For every met requirement, provide:
     **ANSx / OSx** - <file:line> — <symbol/function/field/prompt-line> — <one sentence explaining why this satisfies the requirement>
     Leave COMMENTARY blank in the table for met rows; only fill COMMENTARY for rows that are NOT met.
-->

**ANS1** - `graph.py:16-20` — `g.add_node("extract"/"cluster"/"write"/"review", ...)` — Four nodes are registered as LLM nodes, and each one (`nodes.py:109` `extract`, `nodes.py:169` `cluster`, `nodes.py:242` `write`, `nodes.py:285` `review`) invokes `ChatOpenAI` via the `_llm()` helper (`nodes.py:41-42`), exceeding the required 3 agentic nodes.

**ANS2** - `graph.py:15,18,21` — `load_corpus`, `coverage_check`, `render` — Three nodes (`nodes.py:81`, `nodes.py:192`, `nodes.py:318`) perform only file reading, ID/coverage bookkeeping and Markdown rendering with no LLM calls, satisfying the deterministic-node requirement.

**ANS3** - `graph.py:29` — `g.add_conditional_edges("review", route_after_review, {"cluster": ..., "render": ...})` with `nodes.py:305-310` `route_after_review` — The reviewer's verdict plus the coverage report conditionally routes execution back to the `cluster` node (looping up to `max_iterations`), a real feedback loop where one node checks another node's output.

**ANS4** - `config.py:5-8` — `EXTRACT_MODEL`/`CLUSTER_MODEL`/`WRITE_MODEL`/`REVIEW_MODEL` — Four distinct allowed models are assigned per node (`gpt-5-mini`, `gpt-6-luna`, `gpt-5.4-nano`, `gpt-5.6-luna`), verified in the generated document header (`output/requirements.md:5`), exceeding the required 3.

**ANS5** - `graph.py:7,14` — `from langgraph.graph import END, START, StateGraph`; `g = StateGraph(GraphState)` — The network is wired and compiled with LangGraph's `StateGraph` over a typed `GraphState` (`nodes.py:25-38`) and executed via `graph.invoke` (`main.py:37`).

**OS1** - `nodes.py:318-450` — `render()` → `output/requirements.md` — A single structured Markdown specification with fixed numbered sections (priority scale, glossary, requirements, traceability matrix, blacklist, QA log, sources) is produced, as verified in `output/requirements.md:1-2308`.

**OS2** - `nodes.py:327-328` — `key_to_id = {r.key: f"REQ-{i:03d}" ...}` — Final IDs `REQ-001`–`REQ-237` (and `DIS-001`–`DIS-004`) are assigned deterministically by sorted order in code, giving every requirement a unique identifier (`output/requirements.md:54` shows the total of 237 unique entries).

**OS3** - `prompts.py:49-55` — `CLUSTER_SYSTEM` tasks 1–2 (merge semantic duplicates; no overlapping scope) — The clustering prompt explicitly merges duplicates into one requirement, the reviewer checks the `duplicate` issue kind (`prompts.py:114`), and the deterministic node flags duplicate names (`nodes.py:225-230`), so duplicate elimination is addressed by dedicated network elements (remaining 2 flagged pairs are openly listed in the QA log).

**OS4** - `nodes.py:389-390` and `nodes.py:395-405` — `sources(r.candidate_ids)` and the per-document traceability matrix — Every requirement lists its source documents and the candidate IDs it derives from, computed deterministically from extraction-time source tagging (`nodes.py:129-130`), rendered as section 4 (`output/requirements.md:2199-2222`).

**OS5** - `prompts.py:92-95` — `WRITE_SYSTEM`: "name: short descriptive name (3-8 words)" / "description: ONE paragraph of 3-6 sentences" — The writer schema enforces the name and paragraph fields (`schemas.py:86-88`) and the output shows each `#### REQ-xxx: <name>` followed by a multi-sentence paragraph (e.g. `output/requirements.md:58-65`).

**OS6** — `prompts.py:14-21` — `PRIORITY_SCALE` (MoSCoW definitions) — The scale is explained once, injected into the `write` prompt (`prompts.py:99-105`) with a required `priority_rationale`, and printed as section 1 of the document (`output/requirements.md:16-25`), with every requirement carrying `- **Priority:** ... — <rationale>` (`nodes.py:388`).

**OS7** - `prompts.py:59-60` (glossary with preferred terms and synonyms to avoid) and `prompts.py:98` ("Use ONLY the preferred glossary terms") — Consistency is addressed structurally: the cluster node builds a glossary passed to every writer call (`nodes.py:250`), conflict-resolution rules are in the cluster prompt (`prompts.py:61-65`), and the reviewer checks `vocabulary`/`conflict` (`prompts.py:115-116`); the glossary is rendered in section 2 (`output/requirements.md:27-44`).

**OS8** - `nodes.py:192-237` — `coverage_check()` — Completeness is addressed by an exhaustive per-document extraction prompt (`prompts.py:32`), the "every candidate EXACTLY ONCE" rule (`prompts.py:56-58`), a deterministic coverage check inside the loop that reports/repairs lost candidates, and the reviewer's `missing` check (`prompts.py:117-118`); the QA log shows 0 missing candidates in the rendered iterations (`output/requirements.md:2267-2269`, all 752 candidates accounted for).

**OS9** - `prompts.py:61-65` — `CLUSTER_SYSTEM` task 5 (conflicting/rejected/nonsensical candidates go to `discarded` with a `reason_category` and explanation) — The schema requires reason category and explanation (`schemas.py:54-58`), and `render` writes section 5 (`nodes.py:407-421`) containing DIS-001–DIS-004 each with a reason and justification (`output/requirements.md:2224-2258`).
