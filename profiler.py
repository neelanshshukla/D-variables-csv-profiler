import sys
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

csv_path = sys.argv[1]

df = pd.read_csv(csv_path, dtype=str, keep_default_na=False)
df.columns = [c.strip() for c in df.columns]
df = df.apply(lambda s: s.str.strip())
df = df.replace(["", "NA", "N/A", "null", "NaN", "None", "-"], np.nan)

n_rows = len(df)
result = {}
result["n_rows"] = n_rows
result["n_cols"] = len(df.columns)
result["duplicate_rows"] = int(df.duplicated().sum())

columns = {}
alerts = []

for col in df.columns:
    s = df[col]
    non_missing = s.dropna()
    missing = int(s.isna().sum())
    missing_pct = round(100 * missing / n_rows, 2)

    converted = pd.to_numeric(non_missing, errors="coerce")
    is_numeric = len(non_missing) > 0 and converted.notna().all()

    if is_numeric:
        values = converted
        info = {
            "dtype": "numeric",
            "missing_count": missing,
            "missing_pct": missing_pct,
            "mean": float(values.mean()),
            "median": float(values.median()),
            "std": float(values.std()),
            "min": float(values.min()),
            "max": float(values.max()),
            "q1": float(values.quantile(0.25)),
            "q3": float(values.quantile(0.75)),
        }
    else:
        counts = non_missing.value_counts()
        info = {
            "dtype": "categorical",
            "missing_count": missing,
            "missing_pct": missing_pct,
            "unique": len(counts),
            "top_value": counts.index[0] if len(counts) > 0 else None,
            "top_count": int(counts.iloc[0]) if len(counts) > 0 else 0,
        }

    columns[col] = info

    if missing_pct > 50:
        alerts.append({"type": "high_missing", "column": col})
    if info["dtype"] == "categorical" and info["unique"] / n_rows > 0.5:
        alerts.append({"type": "high_cardinality", "column": col})

result["columns"] = columns
result["alerts"] = alerts

with open("profile.json", "w") as f:
    json.dump(result, f, indent=2)

numeric_cols = [c for c in df.columns if columns[c]["dtype"] == "numeric"]
if numeric_cols:
    n = len(numeric_cols)
    rows = (n + 2) // 3
    fig, axes = plt.subplots(rows, 3, figsize=(15, 4 * rows))
    axes = np.array(axes).flatten()
    for i, col in enumerate(numeric_cols):
        values = pd.to_numeric(df[col], errors="coerce").dropna()
        axes[i].hist(values, bins=20, edgecolor="black")
        axes[i].set_title(col)
    for j in range(n, len(axes)):
        axes[j].set_visible(False)
    fig.tight_layout()
    fig.savefig("histograms.png")

print("Rows:", n_rows)
print("Columns:", len(df.columns))
print("Alerts:", len(alerts))
print("Saved profile.json and histograms.png")
