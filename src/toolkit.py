import argparse
import csv
import json
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
LABELS = {"positive", "neutral", "negative"}
DIMENSIONS = {"accuracy", "instruction_following", "usefulness", "safety"}

def load_jsonl(path):
    with Path(path).open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]

def validate(rows):
    seen, errors = set(), []
    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            errors.append(f"row {i}: expected object")
            continue
        uid = row.get("id")
        if not isinstance(uid, str) or not uid.strip():
            errors.append(f"row {i}: invalid id")
        elif uid in seen:
            errors.append(f"row {i}: duplicate id")
        else:
            seen.add(uid)
        text = row.get("text")
        if not isinstance(text, str) or not text.strip():
            errors.append(f"row {i}: empty or invalid text")
        label = row.get("label")
        if not isinstance(label, str) or label not in LABELS:
            errors.append(f"row {i}: invalid label")
    return {"count": len(rows), "valid": not errors, "errors": errors}

def score(rows):
    if not rows:
        raise ValueError("no evaluation rows")
    seen, values = set(), {d: [] for d in sorted(DIMENSIONS)}
    for i, row in enumerate(rows, 1):
        if not isinstance(row, dict):
            raise ValueError(f"row {i}: expected object")
        uid = row.get("id")
        if not isinstance(uid, str) or not uid.strip() or uid in seen:
            raise ValueError(f"row {i}: invalid or duplicate id")
        seen.add(uid)
        scores = row.get("scores")
        if not isinstance(scores, dict) or set(scores) != DIMENSIONS:
            raise ValueError(f"row {i}: invalid score fields")
        for dim, value in scores.items():
            if type(value) is not int or not 0 <= value <= 2:
                raise ValueError(f"row {i}: scores must be integer 0–2")
            values[dim].append(value)
    return {"count": len(rows), "dimension_means": {d: mean(v) for d, v in values.items()},
            "mean_total_out_of_8": sum(mean(v) for v in values.values())}

def companies(keyword):
    with (ROOT/"companies/platforms.csv").open(encoding="utf-8", newline="") as f:
        return [r for r in csv.DictReader(f) if keyword.casefold() in " ".join(r.values()).casefold()]

def main():
    p = argparse.ArgumentParser()
    subs = p.add_subparsers(dest="command", required=True)
    for cmd in ("validate", "score"):
        subs.add_parser(cmd).add_argument("file")
    subs.add_parser("companies").add_argument("--keyword", default="")
    args = p.parse_args()
    try:
        result = companies(args.keyword) if args.command == "companies" else globals()[args.command](load_jsonl(args.file))
        print(json.dumps(result, indent=2))
        return 1 if args.command == "validate" and not result["valid"] else 0
    except (OSError, ValueError) as exc:
        print(json.dumps({"error": str(exc)}))
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
