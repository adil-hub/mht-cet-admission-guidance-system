import pandas as pd

# Load extracted CSV

df = pd.read_csv("raw_cutoffs.csv")

print("Original Shape:", df.shape)

# Remove completely empty rows

df = df.dropna(how="all")

# Remove completely empty columns

df = df.dropna(axis=1, how="all")

# Remove duplicate rows

df = df.drop_duplicates()

# Save cleaned version

df.to_csv("cleaned_cutoffs.csv", index=False)

print("Cleaned Shape:", df.shape)
print("File Created: cleaned_cutoffs.csv")

print(df.head(20))
