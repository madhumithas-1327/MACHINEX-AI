from pathlib import Path
from pypdf import PdfReader


class PDFProcessor:

    @staticmethod
    def extract_text(file_path: str) -> dict:
        """
        Extract text from an industrial PDF manual.
        Preserve page numbers for future AI citations.
        """

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError("PDF file not found.")

        if path.suffix.lower() != ".pdf":
            raise ValueError("Only PDF files are supported.")

        reader = PdfReader(str(path))

        if reader.is_encrypted:
            raise ValueError("Encrypted PDFs are not supported.")

        pages = []
        total_characters = 0

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            text = text.strip()

            if text:
                pages.append({
                    "page_number": page_number,
                    "text": text
                })
                total_characters += len(text)

        if not pages:
            raise ValueError(
                "No readable text found. The PDF may contain scanned images."
            )

        return {
            "file_name": path.name,
            "total_pages": len(reader.pages),
            "extracted_pages": len(pages),
            "total_characters": total_characters,
            "pages": pages
        }