# Assessment by laguna-s-2.1

## Week 04 Requirements — Task 1
- Awarded: 5b out of 5b
- Commentary: The network is a LangGraph pipeline (load_corpus → extract → cluster → coverage_check → write → review, with review looping back to cluster) that turns a corpus of 20 heterogeneous documents into a single structured requirements specification of 237 requirements plus 4 discarded items. The design cleanly separates deterministic bookkeeping (IDs, source tracing, coverage accounting, rendering) from LLM reasoning, uses four different OpenAI models, and embeds the output specs directly in the LLM prompts and schemas. All 5 ANS and 9 OS requirements are met; the generated artifact includes a priority scale, glossary, per-category requirements with name + paragraph + priority + rationale, a document→requirement traceability matrix, a blacklist section, and a QA log. The only residual issues are a small number of reviewer-flagged duplicates/conflicts/vocabulary issues that remain openly documented in the QA log rather than hidden.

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

**ANS1** - nodes.py:109 (`extract` calls `_llm(config.EXTRACT_MODEL, ExtractionResult)`) and nodes.py:169 (`cluster` calls `_llm(config.CLUSTER_MODEL, ClusteringResult)`), nodes.py:242 (`write` calls `_llm(config.WRITE_MODEL, WrittenRequirement)`), nodes.py:285 (`review` calls `_llm(config.REVIEW_MODEL, ReviewResult)`) — four distinct LLM-invoking nodes in the graph, exceeding the minimum of 3.

**ANS2** - nodes.py:81 (`load_corpus` reads files in code and assigns IDs/kinds/dates with regex), nodes.py:192 (`coverage_check` deterministically dedupes candidate IDs, repairs bookkeeping, flags duplicate names), nodes.py:318 (`render` deterministically assigns REQ-/DIS- IDs and lays out the Markdown) — three deterministic non-AI nodes, exceeding the minimum of 1.

**ANS3** - nodes.py:305-310 (`route_after_review` returns "render" only when the reviewer approves AND coverage is clean, otherwise "cluster"), graph.py:29 (`g.add_conditional_edges("review", route_after_review, {"cluster": "cluster", "render": "render"})`), nodes.py:169-185 (`cluster` on iteration > 1 applies a patch derived from the reviewer feedback + coverage report) — a genuine feedback loop that re-feeds the reviewer's issues and the coverage check back to the cluster step, bounded by `--max-iterations`.

**ANS4** - config.py:5-8 assigns `gpt-5-mini` (extract), `gpt-6-luna` (cluster), `gpt-5.4-nano` (write), and `gpt-5.6-luna` (review) — four different LLM models (the task allows same-vendor models), exceeding the minimum of 3; all are overridable via environment variables.

**ANS5** - graph.py:7 (`from langgraph.graph import END, START, StateGraph`), graph.py:14 (`g = StateGraph(GraphState)`), graph.py:29-30 (`add_conditional_edges`, `add_edge`, `return g.compile()`), and requirements.txt:1 (`langgraph>=0.2`) — the network is implemented in Python's LangGraph framework with a typed `GraphState`.

**OS1** - nodes.py:318-450 (`render` produces one string joined into `output/requirements.md`) with a fixed Contents section (priority scale, glossary, requirements by category, traceability matrix, discarded blacklist, QA log, source documents), confirmed by output/requirements.md:1-14 and output/requirements.md:2261-2308; the run writes a single document via main.py:39.

**OS2** - nodes.py:129 (`C-cid` candidate IDs assigned deterministically as each candidate is produced), nodes.py:328 (`key_to_id = {r.key: f"REQ-{i:03d}" ...}` deterministic final IDs), nodes.py:402 (`DIS-{i:03d}` for discarded), and the output shows REQ-001…REQ-237 plus DIS-001…DIS-004 with no gaps or duplicates.

**OS3** - prompts.py:49-55 (cluster prompt tasks 1-2: merge semantic duplicates, one cohesive testable capability per requirement, no overlapping scope), prompts.py:114 (review checks `duplicate`), prompts.py:96-97 (write prompt: state each fact once), nodes.py:225-229 (`coverage_check` flags duplicate names), and review_log.json iteration 1 lists concrete duplicate issues that drove revision.

**OS4** - nodes.py:129-130 (each candidate stores `doc_id`), nodes.py:243 (`cands = {c.cid: c for c in ...}`), nodes.py:323-324 and 389 (`sources()` derives source documents from candidate IDs, not from LLM claims), nodes.py:395-405 (Section 4 traceability matrix maps each source document to its requirements and discarded items), and each requirement carries "Sources:" and "Derived from candidates:" fields.

**OS5** - schemas.py:86-90 (`WrittenRequirement.name` "3-8 words") and `description` ("One paragraph (3-6 sentences)…"), prompts.py:92-97 (WRITE_SYSTEM requires a 3-8 word name and one 3-6 sentence paragraph), and every requirement in output/requirements.md follows `#### REQ-xxx: <name>` followed by a paragraph (e.g. REQ-001, output/requirements.md:58-65).

**OS6** - prompts.py:14-21 (`PRIORITY_SCALE` defining Must/Should/Could/Won't with explanations), prompts.py:99-105 (WRITE_SYSTEM assigns priority with rationale per requirement), nodes.py:353-359 (`render` prints Section 1 "Priority scale" explaining MoSCoW in the document), and each requirement has `- **Priority:** <p> — <rationale>` (e.g. REQ-001, output/requirements.md:61).

**OS7** - prompts.py:48-60 (cluster builds a glossary of preferred terms + synonyms to avoid and uses them in names), prompts.py:98 (write prompt: use only preferred glossary terms), prompts.py:61-65 (cluster resolves conflicts in favour of recent/authoritative decisions), prompts.py:115-116 (review checks `conflict` and `vocabulary`), and the glossary is rendered as Section 2 (output/requirements.md:27-44).

**OS8** - prompts.py:30-32 (EXTRACT_SYSTEM: be exhaustive, no off-topic), prompts.py:56-58 (cluster: every candidate ID appears exactly once in a requirement or discarded), nodes.py:154-166 and 192-237 (patch-based revisions + deterministic coverage_check so nothing is silently lost), prompts.py:117-118 (review checks `missing`), nodes.py:293 (missing candidates weighted 2× in the iteration score), nodes.py:436-442 (unmapped candidates printed in the QA section), and the report states all 752 candidates are accounted for (REPORT.md:130-132).

**OS9** - prompts.py:61-65 (cluster discards conflicting/rejected/superseded/nonsensical/out-of-scope candidates with a reason_category and explanation), schemas.py:54-58 (`DiscardedRequirement` with `reason_category` and `explanation`), nodes.py:400-421 (render writes Section 5 "Discarded requirements (blacklist)" with DIS-xxx, Reason, Sources, Candidates, explanation), and output/requirements.md:2224-2258 lists 4 discarded items (DIS-001…DIS-004) with reasons (out-of-scope: named-person project-management assignments) and explanations.
