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