# Auditing the committed summaries without downloading datasets or rerunning benchmarks.
#
# Usage: python scripts/audit_results.py [--output results/audit.md]
from __future__ import annotations

import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATASETS = ("sift", "gist", "glove", "deep", "yfcc")
SCHEMES = {"sift": ("independent", "correlated"), "gist": ("independent", "correlated"),
           "glove": ("independent", "correlated"), "deep": ("independent", "correlated"),
           "yfcc": ("native",)}


def read_csv(path: Path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "audit.md")
    args = parser.parse_args()
    errors, cautions = [], []
    coverage = []
    for dataset in DATASETS:
        rows = []
        for scheme in SCHEMES[dataset]:
            for split in ("val", "test"):
                path = ROOT / "results" / f"{dataset}_{scheme}_{split}_summary.csv"
                if not path.exists():
                    errors.append(f"Missing {path.relative_to(ROOT)}")
                    continue
                data = read_csv(path)
                if not data:
                    errors.append(f"Empty {path.relative_to(ROOT)}")
                for row in data:
                    recall = float(row["recall"])
                    if not 0 <= recall <= 1:
                        errors.append(f"Recall outside [0,1] in {path.relative_to(ROOT)}")
                    if float(row["p50_ms"]) < 0 or float(row["p95_ms"]) < float(row["p50_ms"]):
                        errors.append(f"Invalid latency percentiles in {path.relative_to(ROOT)}")
                rows.extend(data)
        planner_path = ROOT / "results" / f"{dataset}_planner_test_summary.csv"
        if not planner_path.exists():
            errors.append(f"Missing {planner_path.relative_to(ROOT)}")
            continue
        planner_rows = read_csv(planner_path)
        if not planner_rows:
            errors.append(f"Empty {planner_path.relative_to(ROOT)}")
        for row in planner_rows:
            recall = float(row["recall"])
            if not 0 <= recall <= 1:
                errors.append(f"Recall outside [0,1] in {planner_path.relative_to(ROOT)}")
            if float(row["p50_ms"]) < 0 or float(row["p95_ms"]) < float(row["p50_ms"]):
                errors.append(f"Invalid planner latency in {planner_path.relative_to(ROOT)}")
            if row["plan"] == "planner" and recall < 0.95:
                cautions.append((dataset, row["scheme"], row["selectivity"], recall))
        coverage.append((dataset, ", ".join(SCHEMES[dataset]), len(rows), len(planner_rows)))

    lines = ["# Committed-result audit", "", "This checks the committed CSV summaries; it does not reproduce timing measurements or validate raw vectors.",
             "", "## Coverage", "", "| Dataset | Label schemes | Sweep summary rows | Live planner rows |",
             "|---|---|---:|---:|"]
    lines += [f"| {d} | {s} | {n} | {p} |" for d, s, n, p in coverage]
    lines += ["", "## Checks", "", f"Structural errors: {len(errors)}."]
    lines += [f"- {e}" for e in errors]
    lines += ["", "## Recall below 0.95 in live planner subgroups", "",
              "The project calibrates mean recall across the whole workload. These subgroup values must not be described as a per-group guarantee.",
              "", "| Dataset | Scheme | Selectivity | Recall@10 |", "|---|---|---:|---:|"]
    lines += [f"| {d} | {s} | {float(sel):.4g} | {recall:.3f} |" for d, s, sel, recall in cautions]
    lines += ["", "## Interpretation", "", "A clean structural audit does not prove that the reported experiment is correct. Reproduce on the original datasets before making stronger claims.", ""]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {args.output}; {len(errors)} structural errors; {len(cautions)} low-recall subgroups")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
