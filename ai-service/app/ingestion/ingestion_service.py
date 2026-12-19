from app.ingestion.pdf_processor import PDFProcessor
from app.ingestion.text_chunker import TextChunker
from app.retrieval.retrieval_service import RetrievalService


class IngestionService:

    @staticmethod
    def process_pdf(file_path: str, original_filename: str = None) -> dict:

        extracted_data = PDFProcessor.extract_text(file_path)

        manual_name = original_filename or extracted_data["file_name"]

        chunks = TextChunker.chunk_pages(
            extracted_data["pages"],
            chunk_size=1000,
            overlap=200
        )

        retrieval_service = RetrievalService()

        indexing_result = retrieval_service.index_chunks(
            manual_name,
            chunks
        )

        return {
            "file_name": manual_name,
            "total_pages": extracted_data["total_pages"],
            "extracted_pages": extracted_data["extracted_pages"],
            "total_chunks": len(chunks),
            "total_characters": extracted_data["total_characters"],
            "indexed_chunks": indexing_result["indexed_chunks"],
            "storage_status": "success",
            "chunks": chunks
        }