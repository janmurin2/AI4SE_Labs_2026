# Assessment by human lecturer

# Week 03 Prompting
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1b
- Commentary: nice choices that go outside (section-defining) prompting frameworks

## Task 2
- Awarded: 1b
- Commentary: nice comparison; good catch about faking empty result sets; notice that for unsolvable line 67, few-shot cheated by hard-coding result set, whereas GKP and ICIO just basically select all from the table; forcing empty result set by WHERE 1=0 would be proper for this one; missing visualisation - but we see some in Task 4

## Task 3
- Awarded: 1b
- Commentary: WAX is very inventive (reminds me of mutation testing - a way to tell how good unit tests are in given software), and it detects hard-coded cheating without need for manual/LLM-based analysis of predictions; the downside is time cost due to need to run the query multiple times and also has limited paralelization (if we mutate the database, we probably cannot run multiple evaluations at once); but the upside is high informativeness and distinction between different kinds of errors

## Task 4
- Awarded: 2b
- Commentary: very good and detailed analysis (definitely re-use this knowledge/skill of yours/LLMs for your diploma thesis); love the varied visualisations, especially heatmaps and EX/WAS vs. time; condider violin plot for inference times, and maybe some other metrics too; for statistical tests, also condider whether parametrical tests would be applicable (and perform tests that will tell you whether you can use the parametrical tests)

# Week 04 Requirements
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 5b
- Commentary: nodes, design choices, and possible improvements are nicely described; preface, glossary, inverse traceability, QA log are nice touch in the output document; caching and paralellism are nice; great re-iteration of consolidator
- Breakdown:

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
