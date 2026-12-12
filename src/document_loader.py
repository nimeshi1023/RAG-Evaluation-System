
from pathlib import Path
from pypdf import PdfReader

# Get the main project directory
BASE_DIR = Path(__file__).resolve().parent.parent

DOCUMENT_FOLDER = BASE_DIR / "documents"


def load_documents():

    documents = []

    pdf_files = list(DOCUMENT_FOLDER.glob("*.pdf"))

    print("Documents folder:", DOCUMENT_FOLDER)
    print("PDF files found:", len(pdf_files))

    for file_path in pdf_files:

        reader = PdfReader(str(file_path))

        for page_number, page in enumerate(reader.pages):

            text = page.extract_text() or ""

            if text.strip():

                documents.append({
                    "document_id": file_path.name,
                    "page": page_number + 1,
                    "text": text
                })

    return documents
