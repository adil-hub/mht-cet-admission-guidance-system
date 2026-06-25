import pdfplumber
import pandas as pd

pdf_file = "2024ENGG_CAP1_CutOff.pdf"

all_data = []

with pdfplumber.open(pdf_file) as pdf:

 for page_no, page in enumerate(pdf.pages, start=1):

    tables = page.extract_tables()

    if tables:

        for table in tables:

            for row in table:

                if row:
                    all_data.append(row)

df = pd.DataFrame(all_data)

df.to_csv("raw_cutoffs.csv", index=False)

print("Extraction Completed")
print("Total Rows:", len(df))
print("File Created: raw_cutoffs.csv")
