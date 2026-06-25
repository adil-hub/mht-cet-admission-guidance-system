import pdfplumber
import re
import pandas as pd

pdf_file = "2024ENGG_CAP1_CutOff.pdf"

records = []

college = ""
branch = ""

with pdfplumber.open(pdf_file) as pdf:

 for page in pdf.pages:

    text = page.extract_text()

    if not text:
        continue

    lines = text.split("\n")

    for line in lines:

        # College Name
        if re.match(r"^\d{5}\s-\s", line):
            college = line.split("-", 1)[1].strip()

        # Branch Name
        elif re.match(r"^\d{10}\s-\s", line):
            branch = line.split("-", 1)[1].strip()

        # Find percentile values
        percentiles = re.findall(
            r"\((\d+\.\d+)\)",
            line
        )

        for p in percentiles:

            records.append(
                [
                    college,
                    branch,
                    float(p)
                ]
            )

df = pd.DataFrame(
records,
columns=[
"College",
"Branch",
"Percentile"
]
)

df.to_csv(
"college_database.csv",
index=False
)

print(df.head())
print("Records:", len(df))
