from app.embeddings.embedding_generator import EmbeddingGenerator
from app.retrieval.vector_store import VectorStore


class RetrievalService:

    def __init__(self):
        self.embedding_generator = EmbeddingGenerator()
        self.vector_store = VectorStore()

    def index_chunks(
        self,
        manual_name,
        chunks,
        equipment_name=None,
        manufacturer=None,
        model_number=None
    ):

        texts = [chunk["text"] for chunk in chunks]

        embeddings = self.embedding_generator.generate_embeddings(
            texts
        )

        self.vector_store.add_chunks(
            manual_name,
            chunks,
            embeddings,
            equipment_name=equipment_name,
            manufacturer=manufacturer,
            model_number=model_number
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

        query_embedding = (
            self.embedding_generator.generate_embeddings(
                [query]
            )[0]
        )

        return self.vector_store.search(
            query_embedding,
            top_k=top_k,
            equipment_name=equipment_name,
            manufacturer=manufacturer,
            model_number=model_number
        )

    def list_manuals(self):

        return self.vector_store.list_manuals()

    def delete_manual(
        self,
        manual_name,
        equipment_name,
        manufacturer,
        model_number
    ):

        return self.vector_store.delete_manual(
            manual_name=manual_name,
            equipment_name=equipment_name,
            manufacturer=manufacturer,
            model_number=model_number
        )