import fitz  # PyMuPDF
from analyse_pdf import analyse_resume_gemini


def extract_text_from_resume(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    doc.close()
    return text


# Path to your resume PDF
pdf_path = "D:/python_projects/AI_Resume_Analyzer/Meena_Balsamy.pdf"
resume_content = extract_text_from_resume(pdf_path)

# Job description to compare against
job_description = """
We are hiring a Python developer with experience in:
- Flask or Django
- REST API development
- PostgreSQL or MySQL
"""

# Run analysis if resume text was successfully extracted
if not resume_content.strip():
    print("Resume content is empty or could not be extracted.")
else:
    result = analyse_resume_gemini(resume_content, job_description)
    print("Resume Analysis:\n")
    print(result)
