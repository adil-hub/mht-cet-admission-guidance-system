import pandas as pd

df = pd.read_csv("college_database.csv")

result = (
    df.groupby(
        ["College", "Branch"]
    )["Percentile"]
    .max()
    .reset_index()
)

result.rename(
    columns={
        "Percentile": "Cutoff"
    },
    inplace=True
)

result.to_csv(
    "predictor_colleges.csv",
    index=False
)

print(result.head(20))
print("Total Colleges:", len(result))