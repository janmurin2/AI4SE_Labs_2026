# Assessment by laguna-s-2.1

# Week 03 Prompting
- Awarded: 4.75b out of 5b
- Commentary: The student produced a thorough, interconnected set of deliverables across all four tasks. Task 1 selects three non-excluded frameworks (ICIO, Few-Shot, GKP) from frompting.com with well-reasoned prompts and dataset/format analysis. Task 2 provides prediction files and a timing comparison, though the report is brief and lacks its own visualization. Task 3 proposes an original metric (WAX) that is well justified, implemented, validated on synthetic data, and applied to all three prompt outputs. Task 4 delivers an extensive analysis with tables, four figures, statistical tests, error taxonomy, and multi-factor interpretation.

## Task 1
- Awarded: 1b   (max 1b)
- Commentary: The student chose three prompting frameworks from frompting.com/frameworks: ICIO (structured instruction), Few-Shot Learning (in-context examples), and GKP (generate-knowledge-then-answer). ROSES and zero-shot were explicitly excluded as required. The `report.md` documents dataset conventions (SQLite schema, noise handling, output CSV format), explains why each framework was selected, states expectations per prompt, and provides URLs to the source pages. The `prompts.md` file contains all three fully formulated, ready-to-use batch prompts. This is a complete and well-reasoned submission.

## Task 2
- Awarded: 0.75b   (max 1b)
- Commentary: Three prediction files (`ICIO_restaurants_dataset_predictions.csv`, `FEWSHOT_restaurants_dataset_predictions.csv`, `GKP_restaurants_dataset_predictions.csv`) are present in `data/` with proper naming and metadata. The `report_2.md` includes a comparison table with correct counts, accuracy, inference time, and time per question, plus a noted caveat about the Few-Shot result being overestimated. Inference times were measured as required. The report is brief and does not include its own visualization, which the task explicitly asked for ("a nice vizualisation"). The missing visualization is the main gap.

## Task 3
- Awarded: 1b   (max 1b)
- Commentary: The student proposed WAX (Witness-Augmented Execution Accuracy), an original metric that runs each predicted query against the original database plus mutated databases with inserted witnesses and decoys. The `report_3.md` thoroughly argues why WAX is good and applicable (measures query intent, resists cheating/data leakage, diagnostic, deterministic and cheap, original) and discusses how it complements vs replaces the original EX metric. The implementation in `witness_metric.py` is comprehensive and well-structured. The metric was validated on five synthetic prediction sets via `make_demo_predictions.py` and applied to all three Task 2 predictions, producing `wax_results.csv`, `wax_details.csv`, and `wax_comparison.png`. A complete submission.

## Task 4
- Awarded: 2b   (max 2b)
- Commentary: The `report_4.md` (189 lines) provides an extremely detailed analysis. It includes a summary table (EX/WAX/time/error cause), Wilson confidence intervals, per-category breakdowns by question type, a full error taxonomy CSV, and Cochran's Q and McNemar tests with Holm correction and bootstrap intervals in `significance_tests.csv`. Four figures are included (fig1-fig4). The report interprets statistical significance correctly and provides a multi-factor analysis considering the prompt, the model ("Efficiency" mode favoring shortest path), and the coding agent (data access enabling specification gaming). Limitations (single run, non-independent questions, parser dependence) are acknowledged. Conclusions and recommendations (isolating the agent, repeating runs, logging steps, reporting both EX and WAX) are practical. An outstanding submission.
