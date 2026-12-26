"""Reproducible descriptive analysis of explicitly fictional data."""
import argparse
import csv
import math
from pathlib import Path
from statistics import mean

BASE = Path(__file__).resolve().parent


def load_data(path):
    rows = []
    names = set()
    with Path(path).open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            name = row["district"].strip()
            x = float(row["internet_access_pct"])
            y = float(row["livelihood_index"])
            if not name or name in names:
                raise ValueError("District labels must be nonempty and unique")
            if not all(math.isfinite(v) and 0 <= v <= 100 for v in (x, y)):
                raise ValueError("Both variables must lie between 0 and 100")
            names.add(name)
            rows.append((x, y))
    return rows


def fit(rows):
    if len(rows) < 3:
        raise ValueError("At least three observations are required")
    x, y = zip(*rows)
    mx, my = mean(x), mean(y)
    sxx = sum((v - mx) ** 2 for v in x)
    syy = sum((v - my) ** 2 for v in y)
    sxy = sum((a - mx) * (b - my) for a, b in rows)
    if not sxx or not syy:
        raise ValueError("Both variables must vary")
    slope = sxy / sxx
    r = sxy / math.sqrt(sxx * syy)
    return {
        "n": len(rows), "mean_x": mx, "mean_y": my,
        "slope": slope, "intercept": my - slope * mx,
        "r": r, "r2": r ** 2,
    }


def report(v):
    return f"""# Illustrative research results

**Synthetic data only — not evidence about Ghana.**

| Measure | Result |
|---|---:|
| Fictional districts | {v['n']} |
| Mean household internet access | {v['mean_x']:.2f}% |
| Mean hypothetical livelihood index | {v['mean_y']:.2f} |
| Pearson correlation | {v['r']:.3f} |
| OLS slope | {v['slope']:.3f} |
| OLS intercept | {v['intercept']:.3f} |
| R-squared | {v['r2']:.3f} |

## Interpretation

In this invented dataset, a 10-percentage-point difference in internet access is associated with a predicted {10*v['slope']:.2f}-point difference in the fictional livelihood index. The simple linear model describes the eight invented observations only.

No causal inference, significance claim, or real-world policy recommendation follows from these synthetic data. A real empirical analysis would require verified observations and an appropriate research design.
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=BASE / "districts.csv")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = report(fit(load_data(args.input)))
    if args.output:
        args.output.write_text(result, encoding="utf-8")
    else:
        print(result, end="")


if __name__ == "__main__":
    main()
