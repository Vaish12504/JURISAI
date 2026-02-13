import pdfplumber
import os

# Path to your PDF
pdf_path = "raw_pdfs/M_S_Indian_Oil_Corporation_vs_M_S_Nepc_India_Ltd_Ors_on_20_July_2006.pdf"

# Output file path
output_path = "raw_text/ioc_vs_nepc.txt"

clean_text = ""

with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:
        text = page.extract_text()
        if text:
            clean_text += text + "\n"

# Save extracted text
with open(output_path, "w", encoding="utf-8") as f:
    f.write(clean_text)

print(" Extraction complete! Check raw_text folder.")
