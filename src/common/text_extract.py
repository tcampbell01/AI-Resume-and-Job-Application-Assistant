from docx import Document
import io


def extract_resume_text(file_name: str, file_bytes: bytes) -> str:
    lower_name = file_name.lower()

    if lower_name.endswith(".txt"):
        return file_bytes.decode("utf-8")

    if lower_name.endswith(".docx"):
        doc = Document(io.BytesIO(file_bytes))
        paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
        return "\n".join(paragraphs)

    raise ValueError("Unsupported file type. Supported: .txt, .docx")