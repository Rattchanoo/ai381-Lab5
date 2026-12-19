import csv
import html
from collections import Counter
from pathlib import Path
from statistics import mean

def load_csv(path):
    with open(path, newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    for row in rows:
        if "monthly_fee" in row:
            row["monthly_charges"] = row.pop("monthly_fee")

    return rows

reference = load_csv("data/churn_v1.csv")
current = load_csv("data/churn_v2.csv")

numeric = ["tenure_months", "monthly_charges", "support_calls"]
categorical = ["contract", "internet_service", "churn"]

results = []

for column in numeric:
    old = [float(row[column]) for row in reference]
    new = [float(row[column]) for row in current]

    old_mean = mean(old)
    new_mean = mean(new)
    change = abs(new_mean - old_mean) / max(abs(old_mean), 0.000001) * 100

    status = "Drift detected" if change > 10 else "No significant drift"

    results.append(
        (column, f"{old_mean:.2f}", f"{new_mean:.2f}",
         f"{change:.2f}%", status)
    )

for column in categorical:
    old_counts = Counter(row[column] for row in reference)
    new_counts = Counter(row[column] for row in current)

    old_total = len(reference)
    new_total = len(current)

    categories = set(old_counts) | set(new_counts)

    difference = max(
        abs(old_counts.get(value, 0) / old_total -
            new_counts.get(value, 0) / new_total)
        for value in categories
    ) * 100

    status = "Drift detected" if difference > 10 else "No significant drift"

    results.append(
        (column, "Reference distribution", "Current distribution",
         f"{difference:.2f} percentage points", status)
    )

detected = sum(result[4] == "Drift detected" for result in results)

rows_html = ""
for column, old, new, change, status in results:
    rows_html += f"""
    <tr>
      <td>{html.escape(column)}</td>
      <td>{html.escape(old)}</td>
      <td>{html.escape(new)}</td>
      <td>{html.escape(change)}</td>
      <td>{html.escape(status)}</td>
    </tr>
    """

report = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Churn Data Drift Report</title>
<style>
body {{ font-family: Arial; margin: 40px; }}
table {{ border-collapse: collapse; width: 100%; }}
th, td {{ border: 1px solid #ccc; padding: 10px; text-align: left; }}
th {{ background: #eeeeee; }}
</style>
</head>
<body>
<h1>Churn Data Drift Report</h1>
<p>Reference dataset: churn_v1.csv ({len(reference)} rows)</p>
<p>Current dataset: churn_v2.csv ({len(current)} rows)</p>
<h2>Summary</h2>
<p>Columns analyzed: {len(results)}</p>
<p>Columns with detected drift: {detected}</p>
<h2>Column comparison</h2>
<table>
<tr><th>Column</th><th>Reference</th><th>Current</th>
<th>Difference</th><th>Result</th></tr>
{rows_html}
</table>
<p>Method: Relative mean difference for numerical columns and maximum
category proportion difference for categorical columns.</p>
<p>Threshold: 10%. This is a custom statistical comparison,
not an Evidently report.</p>
</body>
</html>
"""

Path("reports/drift_report.html").write_text(report, encoding="utf-8")
print("Drift report created: reports/drift_report.html")
print(f"Rows: reference={len(reference)}, current={len(current)}")
print(f"Columns with drift: {detected}/{len(results)}")
