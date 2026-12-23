# Portfolio progression
| Phase | Build | Evidence to publish |
|---|---|---|
| 1 | Sentiment labeller | 100 synthetic examples, rubric, error log |
| 2 | Response ranker | 30 prompt pairs, preference reasons, sources |
| 3 | Annotation validator | Schema, data checks, reproducible quality report |
| 4 | Prompt regression tester | Unit tests, pass/fail cases, CI, failure analysis |
| 5 | RAG evaluation harness | Answer correctness, citation checks, retrieval, abstention, baseline |
| 6 | Evaluated AI agent | Architecture, tools, tests, repeatable evaluation and monitoring |

The starter code supports phases 1–3 with minimal data and does not implement RAG or an agent. For each build, explain design decisions, limitations and use of AI assistance. Publish only synthetic or licensed data. Compare against a baseline, not invented scores.
