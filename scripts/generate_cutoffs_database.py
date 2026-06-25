import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Load files
cutoffs = pd.read_csv(BASE_DIR / "category_cutoffs.csv")
master = pd.read_csv(BASE_DIR / "database" / "colleges_master.csv")

# Merge to get CollegeID
merged = cutoffs.merge(
    master[["CollegeID", "CollegeName"]],
    left_on="College",
    right_on="CollegeName",
    how="left"
)

# Build normalized cutoff table
final = merged[
    ["CollegeID", "Branch", "Category", "Cutoff"]
].copy()

final["Gender"] = "All"
final["Round"] = 1
final["Year"] = 2024

# Reorder columns
final = final[
    [
        "CollegeID",
        "Branch",
        "Category",
        "Gender",
        "Round",
        "Year",
        "Cutoff"
    ]
]

# Save
final.to_csv(
    BASE_DIR / "database" / "cutoffs_2024.csv",
    index=False
)

print("Cutoff database created successfully!")
print("Total Records:", len(final))
print(final.head())