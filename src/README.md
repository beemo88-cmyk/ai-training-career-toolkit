# Local practice CLI
From repository root:
- python src/toolkit.py validate datasets/annotation-demo.jsonl
- python src/toolkit.py score datasets/evaluation-demo.jsonl
- python src/toolkit.py companies --keyword annotation

Validation checks unique IDs, nonempty text and allowed labels. Scoring aggregates manually supplied rubric scores and reports per-dimension means; it does not actually judge model outputs. Company search operates on the static directory, not the web.
