from io import BytesIO

from pypdf import PdfReader
from docx import Document


def extract_resume_text(uploaded_file):
    filename = uploaded_file.name.lower()
    file_bytes = uploaded_file.getvalue()

    if len(file_bytes) > 10 * 1024 * 1024:
        raise ValueError("Maximum supported file size is 10 MB.")

    if filename.endswith(".pdf"):
        reader = PdfReader(BytesIO(file_bytes))

        text = []

        for page in reader.pages:
            text.append(page.extract_text() or "")

        return "\n".join(text)

    elif filename.endswith(".docx"):
        document = Document(BytesIO(file_bytes))

        paragraphs = [
            paragraph.text
            for paragraph in document.paragraphs
        ]

        for table in document.tables:
            for row in table.rows:
                for cell in row.cells:
                    paragraphs.append(cell.text)

        return "\n".join(paragraphs)

    else:
        raise ValueError("Only PDF and DOCX files are supported.")