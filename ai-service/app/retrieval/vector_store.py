import sqlite3
import json
import numpy as np
from pathlib import Path


class VectorStore:
    def __init__(self):
        self.db_path = Path(__file__).resolve().parents[2] / "vector_store.db"
        self.initialize_database()

    def initialize_database(self):
        with sqlite3.connect(self.db_path) as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS document_chunks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    manual_name TEXT NOT NULL,
                    page_number INTEGER NOT NULL,
                    chunk_text TEXT NOT NULL,
                    embedding BLOB NOT NULL,
                    dimension INTEGER NOT NULL
                )
            """)
            connection.commit()

    def add_chunks(self, manual_name, chunks, embeddings):
        if len(chunks) != len(embeddings):
            raise ValueError("Chunks and embeddings count must match")

        with sqlite3.connect(self.db_path) as connection:
            for chunk, embedding in zip(chunks, embeddings):
                vector = np.asarray(embedding, dtype=np.float32)

                connection.execute("""
                    INSERT INTO document_chunks
                    (manual_name, page_number, chunk_text, embedding, dimension)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    manual_name,
                    chunk["page_number"],
                    chunk["text"],
                    vector.tobytes(),
                    len(vector)
                ))

            connection.commit()

    def search(self, query_embedding, top_k=5):
        query = np.asarray(query_embedding, dtype=np.float32)
        query_norm = np.linalg.norm(query)

        if query_norm == 0:
            raise ValueError("Query embedding cannot be zero")

        results = []

        with sqlite3.connect(self.db_path) as connection:
            rows = connection.execute("""
                SELECT manual_name, page_number, chunk_text,
                       embedding, dimension
                FROM document_chunks
            """).fetchall()

        for manual, page, content, blob, dimension in rows:
            if dimension != len(query):
                continue

            vector = np.frombuffer(blob, dtype=np.float32)
            vector_norm = np.linalg.norm(vector)

            if vector_norm == 0:
                continue

            score = float(
                np.dot(query, vector) /
                (query_norm * vector_norm)
            )

            results.append({
                "manual_name": manual,
                "page_number": page,
                "text": content,
                "similarity_score": score
            })

        results.sort(
            key=lambda item: item["similarity_score"],
            reverse=True
        )

        return results[:top_k]
        