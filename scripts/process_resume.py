import json

from pdf_extractor import extract_text_from_pdf
from ai_extractor import extract_candidate_details
from validate_candidate import validate_candidate


def process_resume(pdf_path):

    print("\n1. Extracting PDF text...")

    resume_text = extract_text_from_pdf(pdf_path)
    print("Extended text length :",
          len(resume_text))
    print("First 500 characters:")
    print(resume_text[:500])
    if not resume_text:
        print("PDF extraction failed.")
        return None

    print("PDF extraction successful!")

    print("\n2. Extracting candidate information using Gemini...")

    candidate_data = extract_candidate_details(resume_text)

    if not candidate_data:
        print("AI extraction failed.")
        return None

    print("Candidate information extracted!")

    print("\n3. Validating candidate information...")

    validation_result = validate_candidate(candidate_data)

    print("\n4. Final Candidate Report")

    print(json.dumps(validation_result, indent=4))

    return validation_result


if __name__ == "__main__":

    pdf_path = "data/private/sample_resume.pdf"

    process_resume(pdf_path)