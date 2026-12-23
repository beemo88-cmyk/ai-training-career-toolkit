# AI Training Career Toolkit

A practical, UK-oriented open learning resource for entry-level data annotation, AI training, LLM evaluation, quality assurance and AI engineering. Start applying to suitable opportunities while developing evidence of your skills. No hiring guarantees; individual eligibility and contractor terms vary.

## Start here

1. [Career roadmap](roadmap/CAREER-ROADMAP.md) | [PDF handbook](docs/AI-Training-and-Evaluation-Career-Roadmap.pdf)
2. [20-platform directory](companies/README.md) and [CSV](companies/platforms.csv)
3. [Free credential directory](certifications/README.md)
4. [Original practice assessments](assessments/README.md), [evaluation rubric](evaluation/RUBRIC.md)
5. [Projects](projects/README.md), [sample dataset](datasets/README.md), [validation tools](src/README.md)
6. [Application templates](templates/README.md), [blank progress trackers](trackers/README.md)

## Run the local tools

Python 3.10+; no external packages, API key, or paid service required.

```bash
python -m unittest discover -s tests -v
python src/toolkit.py validate datasets/annotation-demo.jsonl
python src/toolkit.py score datasets/evaluation-demo.jsonl
python src/toolkit.py companies --keyword evaluation
```

The bundled data are synthetic examples; the tools are deterministic local practice aids, not employer assessments or an automated hiring system. See [next-stage projects](projects/README.md).

## Public/private boundary

Only public learning resources and blank templates belong in this repository. Store completed trackers, CVs, personal details, contractor agreements and employer assessments privately. Never submit applications or use AI on assessments without permission. No affiliations with listed providers. Course and employment details change.

Original code and instructional materials are MIT-licensed. Provider names, external links, third-party content and trademarks are not relicensed.
