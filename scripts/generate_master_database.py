import pandas as pd

# Load category cutoff database
df = pd.read_csv("category_cutoffs.csv")

# Get unique colleges
colleges = sorted(df["College"].dropna().unique())

master = pd.DataFrame({
    "CollegeID": range(1, len(colleges) + 1),
    "CollegeName": colleges,
    "City": "",
    "District": "",
    "University": "",
    "CollegeType": "",
    "Autonomous": "",
    "NAAC": "",
    "NBA": "",
    "NIRF": "",
    "Website": "",
    "Latitude": "",
    "Longitude": ""
})

master.to_csv("database/colleges_master.csv", index=False)

print("Master database created successfully.")
print("Total Colleges:", len(master))
print(master.head())