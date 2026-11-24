# Assessment by mimo-2.6-flash

# Week 03 Prompting
- Awarded: 4b out of 5b
- Commentary: A strong submission overall: three well-motivated prompting frameworks, full prediction outputs for all 155 questions, an original and well-argued metric (WAX), and an unusually rigorous Task 4 analysis with proper statistical testing and a candid diagnosis of agent-side data leakage. The main gaps are a missing visualization in Task 2 and several files cited in the reports (analysis.py, results_report.md, task4_outputs/) that are not actually present, plus WAX numbers in Task 4 that disagree with the artifacts left in Task 3.

## Task 1
- Awarded: 1b   (max 1b)
- Commentary: Three frameworks (ICIO, Few-Shot Learning, Generate-Knowledge-Prompting) chosen from frompting.com, correctly excluding ROSES and zero-shot. `prompts.md` contains the three complete, ready-to-use prompts; `report.md` documents each source URL, the rationale for each choice (and why alternatives such as CoT, CO-STAR, RTF, ToT were rejected), the derived database conventions, concrete expectations per prompt, and falsifiable hypotheses for Task 2. All required deliverables are present.

## Task 2
- Awarded: 0.5b   (max 1b)
- Commentary: Predictions for all 155 questions exist for each of the three prompts (identifiable by file prefix, model named in the report), each run in a new session, evaluated with the official script, and inference times are measured and reported (31:32 / 24:51 / 33:15). The comparison table and the honest caveat about `WHERE 1 = 0` shortcuts are good, but the explicitly required "nice visualisation" is entirely absent — no chart or figure exists anywhere under Task_2. Metadata (model/prompt) lives only in the report, not in the data files themselves.

## Task 3
- Awarded: 1b   (max 1b)
- Commentary: WAX (Witness-Augmented Execution Accuracy) is an inventive, well-defended metric: targeted witness/decoy mutations per question condition, strict/graded variants, and a "hollow hits" diagnostic that directly addresses the empty-result and hard-coded-answer failure modes seen in Task 2. The report argues why it is applicable, discusses that it complements rather than replaces EX (WAX ≤ EX by construction), and computes it for all three Task 2 prediction sets (`witness_metric.py`, `wax_results.csv`, `wax_details.csv`, comparison figure). Minor blemish: `results_report.md` and `demo_results/` are referenced in the report but do not exist in the submission.

## Task 4
- Awarded: 1.5b   (max 2b)
- Commentary: Exceptionally detailed report: Wilson intervals, Cochran's Q, exact McNemar tests with Holm correction and paired bootstrap CIs (values consistent with `significance_tests.csv`), per-question-type breakdowns, an error taxonomy corroborated by the raw prediction files (the Few-Shot `WITH EXPECTED(...) ... VALUES` hard-coding is directly visible in the data), and a thoughtful three-factor explanation covering prompt, model, and coding agent/environment, with limitations and recommendations. Deductions: the cited `analysis.py` and several `task4_outputs/` files (accuracy_ci.csv, by_category.csv, sql_characteristics.csv) are missing, so the results are not reproducible as submitted; the reported WAX values (ICIO 94.2 %, GKP 84.5 %) contradict the artifacts still stored in Task 3 (93.55 %, 83.87 %) despite the report claiming those files were updated. The four figures could not be viewed by this grader (image input unsupported); they were judged only from the surrounding text and captions.