import pdfplumber


def extract_text_from_pdf(pdf_file):

    extracted_text = ""

    with pdfplumber.open(pdf_file) as pdf:

        for page in pdf.pages:

            text = page.extract_text()

            if text:
                extracted_text += text

    return extracted_text