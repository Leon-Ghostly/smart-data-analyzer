import pandas as pd
import sys
import os
from datetime import datetime
import matplotlib.pyplot as plt

print("\n[INFO] Smart Data Analyzer Starting...")

# =============================
# FILE INPUT
# =============================
if len(sys.argv) < 2:
    print("[ERROR] Drag & drop a CSV file into run_analysis.bat")
    sys.exit()

file_path = sys.argv[1]

# =============================
# OUTPUT FOLDER
# =============================
output_folder = "output"
os.makedirs(output_folder, exist_ok=True)

timestamp = datetime.now().strftime("%Y-%m-%d")

# =============================
# LOAD DATA
# =============================
df = pd.read_csv(file_path)
df = df.drop_duplicates()
df = df.fillna(0)

print("[SUCCESS] Data loaded & cleaned")

# =============================
# SMART COLUMN DETECTION
# =============================
columns = [col.lower() for col in df.columns]

def find_column(possible_names):
    for name in possible_names:
        for col in df.columns:
            if name in col.lower():
                return col
    return None

country_col = find_column(["country", "pais", "region"])
value_col = find_column(["confirmed", "sales", "revenue", "amount", "total"])

# =============================
# SUMMARY
# =============================
if country_col and value_col:

    summary = df.groupby(country_col)[value_col].sum().sort_values(ascending=False)

    summary_file = f"{output_folder}/summary_{timestamp}.csv"
    summary.to_csv(summary_file)

    print("[SUCCESS] Summary generated")

    # TOP 10
    top10 = summary.head(10)

    top10_file = f"{output_folder}/top10_{timestamp}.csv"
    top10.to_csv(top10_file)

    # CHART
    plt.figure(figsize=(10,5))
    top10.plot(kind="bar")
    plt.title("Top 10 Results")

    chart_file = f"{output_folder}/chart_{timestamp}.png"
    plt.savefig(chart_file)

    print("[SUCCESS] Chart generated")

else:
    print("[WARNING] No compatible columns detected")

print("\n🎉 ANALYSIS COMPLETED")
