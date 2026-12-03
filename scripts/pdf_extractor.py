import fitz


def extract_text_from_pdf(pdf_path):
    """Extract text from a PDF file."""

    try:
        document = fitz.open(pdf_path)

        extracted_text = ""

        for page_number, page in enumerate(document):
            text = page.get_text()
            extracted_text += text + "\n"

        document.close()

        if not extracted_text.strip():
            raise ValueError(
                "No readable text found in PDF."
            )

        return extracted_text

    except Exception as error:
        print(f"PDF extraction error: {error}")
        return None


if __name__ == "__main__":
    pdf_path = "data/private/sample_resume.pdf"

    result = extract_text_from_pdf(pdf_path)

    if result:
        print("PDF extraction successful!")
        print(result)