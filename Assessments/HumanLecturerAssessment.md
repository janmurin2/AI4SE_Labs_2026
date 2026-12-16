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

# Week 05 Designing
- Awarded: 5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 1.5b
- Commentary: nice that you first went for structured analysis of the requirements before exploring the options; the architecture exploration features some nice deep dives and curious questions, that's the way to go; tiny detail that caught my attention is phrase 'stav poznania' - a favourite one of company co-owner/researcher I partly work under - hold onto that one

## Task 2
- Awarded: 1.5b
- Commentary: very thoughtful and detailed reiterations of the ADR; discussing, selecting, and optimizing towards a specific ADR template is a wonderful idea; great that you feature decision reasoning - an important part many missed, you have both  short and detailed version; the weighing matrix is a great addition, the one feature I would add is reasoning about individual scores - why exactly is Payment consistency for B equal to 3 (to enable auditing the matrix); you also show several ADRs, I take it one is major and others are for some subparts - this enables more detailed for important subsparts, maybe better modularization, work distribution and tracing, just make sure that such 'sub-decisions' can easily be found from the 'landing', i.e. main document or main part of the document

## Task 3
- Awarded: 2b
- Commentary: great that you observe some quality and speed improvements with the skill; the shortcomings could be mitigated by refining the skill; depending on the task and your goal, you may refine the skill towards (almost full) autonomy, or towards more meaningful conversation; the point is that if you walk the same path, you should not have to deal will hurdles and obstacles you had to deal with the first time; fantastic that your skill includes runnables code (finally, someone!), note that you can use runnable code also for quality gates and immediate feedback in the skill; additional files such as template and question/quality check lists are also a great touch; the skill is nicely detailed, and inclusion of quality checks is also nice; the habit of storing completed (complex) tasks/sessions as skills and reusing them can help you create your own personal toolbox you can rely on

# Week 06 Implementation
- Awarded: 4.5b out of 5b
- Commentary: Breakdown below

## Task 1
- Awarded: 0.5b
- Commentary: CLI commands are the most reasonable option here, so nice

## Task 2
- Awarded: 1b
- Commentary: AST-based chunking with size-based fallback is a great choice (nice remark that you implement it despite the example repo not containing such case), especially with the size-based chunks having overlaps to mitigate context-based information loss; you could have also included non-code files - they may bring in extra information not present or obvious from code (but you are correct about excluding .git, build artifacts, etc.)

## Task 3
- Awarded: 1.5b
- Commentary: TF-IDF is an okay choice (but you make cool additions with LSA and SVD), but an embedding model (even a small one) would have been more interesting; same way .npz is a nice choice over plain JSON, but vector database was the meta here; cool that your embeddings include a header

## Task 4
- Awarded: 0.5b
- Commentary: cosine for vector similarity is the default, but usually also the best, so nice; nice that you perform explicit evaluation of your choices

## Task 5
- Awarded: 1b
- Commentary: nice that your setup worked for most cases; great that you analyse the failing cases and the causes

## Bonus 1
- Awarded: 0b
- Commentary: nothing submitted

# Week 08 Dissecting
- Awarded: 5b out of 5b
- Commentary: task4 - I also found https://github.com/anthropics/claude-code/issues/27359 but perhaps overkill for this lab - a custom agent is a good option; task 8 - you kinda broke the 4th wall and partly defeated the purpose in the conversation - the agent was aware that it is supposed to use a rule because that was stated in the task files - we wanted to see if it applies a rule without knowing that rules are a big deal for us

## Task 1 - System prompt
- Awarded: 0.5b

## Task 2 - Slash command
- Awarded: 0.5b

## Task 3 - AGENTS.md
- Awarded: 0.5b

## Task 4 - Profile / mode
- Awarded: 0.5b

## Task 5 - Skill
- Awarded: 0.5b

## Task 6 - Subagents
- Awarded: 0.5b

## Task 7 - MCP tools
- Awarded: 0.5b

## Task 8 - Rules
- Awarded: 0.5b

## Task 9 - Stored configuration
- Awarded: 1b

## Task 10 - Bonus: typical LLM workflow
- Awarded: 0b
