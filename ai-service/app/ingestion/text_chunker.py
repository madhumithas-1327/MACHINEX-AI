class TextChunker:

    @staticmethod
    def chunk_pages(
        pages: list,
        chunk_size: int = 1000,
        overlap: int = 200
    ) -> list:
        """
        Split manual pages into overlapping text chunks.
        Preserve page numbers for source citations.
        """

        if chunk_size <= 0:
            raise ValueError("Chunk size must be greater than zero.")

        if overlap < 0 or overlap >= chunk_size:
            raise ValueError(
                "Overlap must be non-negative and smaller than chunk size."
            )

        chunks = []
        chunk_id = 1

        for page in pages:
            text = page["text"].strip()
            page_number = page["page_number"]

            start = 0

            while start < len(text):
                end = min(start + chunk_size, len(text))
                content = text[start:end].strip()

                if content:
                    chunks.append({
                        "chunk_id": chunk_id,
                        "page_number": page_number,
                        "text": content
                    })
                    chunk_id += 1

                if end == len(text):
                    break

                start = end - overlap

        return chunks