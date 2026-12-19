from app.embeddings.embedding_generator import EmbeddingGenerator
from app.retrieval.vector_store import VectorStore


class RetrievalService:

    def __init__(self):
        self.embedding_generator = EmbeddingGenerator()
        self.vector_store = VectorStore()

    def index_chunks(self, manual_name, chunks):
        texts = [chunk["text"] for chunk in chunks]

        embeddings = self.embedding_generator.generate_embeddings(
            texts
        )

        self.vector_store.add_chunks(
            manual_name, chunks, embeddings
        )

        return {
            "status": "success",
            "indexed_chunks": len(chunks)
        }

    def search_manuals(
        self,
        query,
        top_k=5,
        equipment_name=None,
        manufacturer=None,
        model_number=None
    ):
        search_query = query

        # Add equipment context to the search query
        equipment_context = [
            equipment_name,
            manufacturer,
            model_number
        ]

        context = " ".join(
            str(value)
            for value in equipment_context
            if value
        )

        if context:
            search_query = f"{context} {query}"

        query_embedding = (
            self.embedding_generator.generate_embeddings(
                [search_query]
            )[0]
        )

        results = self.vector_store.search(
            query_embedding, top_k
        )

        return results