import pdfplumber
import pandas as pd
import re

CATEGORY_MAP = {
"GOPENS": "OPEN",
"GOPENH": "OPEN",
"GOBCS": "OBC",
"GOBCH": "OBC",
"GSCS": "SC",
"GSCH": "SC",
"GSTS": "ST",
"GSTH": "ST",
"GSEBCS": "EWS",
"GSEBCH": "EWS",
"EWS": "EWS",
"TFWS": "TFWS"
}

records = []

college = ""
branch = ""

with pdfplumber.open("2024ENGG_CAP1_CutOff.pdf") as pdf:

 for page in pdf.pages:

    text = page.extract_text()

    if not text:
        continue

    lines = text.split("\n")

    for i, line in enumerate(lines):

        # College
        if re.match(r"^\d{5}\s-\s", line):
            college = line.split("-", 1)[1].strip()

        # Branch
        elif re.match(r"^\d{10}\s-\s", line):
            branch = line.split("-", 1)[1].strip()

        # Category header
        elif "GOPENS" in line:

            categories = line.replace("Stage", "").split()

            if i + 3 < len(lines):

                percentile_line = lines[i + 3]

                percentiles = re.findall(
                    r"\((\d+\.\d+)\)",
                    percentile_line
                )

                for cat, pct in zip(categories, percentiles):

                    if cat in CATEGORY_MAP:

                        records.append([
                            college,
                            branch,
                            CATEGORY_MAP[cat],
                            float(pct)
                        ])

df = pd.DataFrame(
records,
columns=[
"College",
"Branch",
"Category",
"Cutoff"
]
)

df.to_csv(
"category_cutoffs.csv",
index=False
)

print("Records:", len(df))
print(df.head(20))
