import pdfplumber

with pdfplumber.open("2024ENGG_CAP1_CutOff.pdf") as pdf:

    page = pdf.pages[0]

    text = page.extract_text()

    print(text)