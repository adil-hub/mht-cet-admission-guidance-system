import pdfplumber

with pdfplumber.open("2024ENGG_CAP1_CutOff.pdf") as pdf:

    page = pdf.pages[0]

    text = page.extract_text()

    lines = text.split("\n")

    for i, line in enumerate(lines):

        if "GOPENS" in line:
            print("HEADER:")
            print(line)

            print("\nNEXT LINE:")
            print(lines[i+1])

            print("\nNEXT NEXT LINE:")
            print(lines[i+2])

            break