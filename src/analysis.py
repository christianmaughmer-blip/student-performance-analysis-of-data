print("RUNNING analysis.py")
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE = Path(__file__).resolve().parents[1]
CSV = BASE / "data" / "student.csv"
OUT = BASE / "outputs" / "charts"
OUT.mkdir(parents=True, exist_ok=True)

print("Reading:", CSV)

# Robust read for messy CSV encodings
df = pd.read_csv(CSV, encoding="cp1252", encoding_errors="replace")

# Clean
df.columns = [c.strip() for c in df.columns]
df = df.drop_duplicates().dropna()

print("Shape:", df.shape)
print("Columns:", list(df.columns))

# Make one guaranteed chart using the first numeric column
num_cols = df.select_dtypes("number").columns.tolist()
if not num_cols:
    raise ValueError("No numeric columns found to chart.")

grades = ["G1", "G2", "G3"]

for col in grades:
    if col in df.columns:
        plt.figure()
        df[col].hist(bins=10)
        plt.title(f"Distribution of {col}")
        plt.xlabel(col)
        plt.ylabel("Count")
        plt.savefig(OUT / f"{col}_distribution.png", bbox_inches="tight")
        plt.close()

print("Saved grade distribution charts.")

print("Saved:", OUT / "test_chart.png")

# Correlation heatmap for grades
grade_cols = ["G1", "G2", "G3"]

if all(col in df.columns for col in grade_cols):
    corr = df[grade_cols].corr()

    plt.figure(figsize=(6,5))
    sns.heatmap(corr, annot=True, cmap="coolwarm")

    plt.title("Grade Correlation Heatmap")
    plt.savefig(OUT / "grade_correlation_heatmap.png", bbox_inches="tight")
    plt.close()

    print("Saved correlation heatmap.")


Charts will be saved in the `outputs/charts` folder.

## Example Analysis

The analysis identifies patterns in student grade distributions and highlights relationships between multiple grading periods.

## Author

Christian Maughmer  
Computer Science Graduate