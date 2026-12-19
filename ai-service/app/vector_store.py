import faiss
import numpy as np
import json
import os

from sentence_transformers import SentenceTransformer


class VectorStore:

    def __init__(self):

        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

        self.dimension = 384

        self.index = faiss.IndexFlatIP(self.dimension)

        self.documents = []

        self.index_path = "faiss_index/machinex.index"
        self.metadata_path = "faiss_index/metadata.json"

        os.makedirs("faiss_index", exist_ok=True)

    # Generate and store embeddings
    def add_documents(self, texts):

        embeddings = self.model.encode(
            texts,
            normalize_embeddings=True
        )

        embeddings = np.asarray(
            embeddings,
            dtype="float32"
        )

        self.index.add(embeddings)

        self.documents.extend(texts)

        print("Documents stored successfully!")

    # Save FAISS index
    def save_index(self):

        faiss.write_index(
            self.index,
            self.index_path
        )

        with open(self.metadata_path, "w", encoding="utf-8") as file:

            json.dump(self.documents, file, indent=4)

        print("FAISS index saved successfully!")

    # Load existing index
    def load_index(self):

        if os.path.exists(self.index_path):

            self.index = faiss.read_index(
                self.index_path
            )

            with open(self.metadata_path, "r", encoding="utf-8") as file:

                self.documents = json.load(file)

            print("FAISS index loaded successfully!")

        else:

            print("No saved index found!")

    # Search similar documents
    def search(self, query, top_k=3):

        query_embedding = self.model.encode(
            [query],
            normalize_embeddings=True
        )

        query_embedding = np.asarray(
            query_embedding,
            dtype="float32"
        )

        scores, indices = self.index.search(
            query_embedding,
            min(top_k, len(self.documents))
        )

        results = []

        for score, idx in zip(scores[0], indices[0]):

            if idx != -1:

                results.append({
                    "document": self.documents[idx],
                    "similarity_score": float(score)
                })

        return results