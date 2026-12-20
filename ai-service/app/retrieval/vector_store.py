import sqlite3
import numpy as np
from pathlib import Path


class VectorStore:

    def __init__(self):
        self.db_path = (
            Path(__file__).resolve().parents[2] / "vector_store.db"
        )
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
                    dimension INTEGER NOT NULL,
                    equipment_name TEXT,
                    manufacturer TEXT,
                    model_number TEXT
                )
            """)

            columns = {
                row[1] for row in connection.execute(
                    "PRAGMA table_info(document_chunks)"
                ).fetchall()
            }

            for column in (
                "equipment_name", "manufacturer", "model_number"
            ):
                if column not in columns:
                    connection.execute(
                        f"ALTER TABLE document_chunks ADD COLUMN {column} TEXT"
                    )

            connection.commit()

    def add_chunks(
        self, manual_name, chunks, embeddings,
        equipment_name=None, manufacturer=None, model_number=None
    ):
        if len(chunks) != len(embeddings):
            raise ValueError("Chunks and embeddings count must match")

        with sqlite3.connect(self.db_path) as connection:
            for chunk, embedding in zip(chunks, embeddings):
                vector = np.asarray(embedding, dtype=np.float32)

                connection.execute("""
                    INSERT INTO document_chunks (
                        manual_name, page_number, chunk_text,
                        embedding, dimension, equipment_name,
                        manufacturer, model_number
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    manual_name, chunk["page_number"], chunk["text"],
                    vector.tobytes(), len(vector), equipment_name,
                    manufacturer, model_number
                ))

            connection.commit()

    def search(
        self, query_embedding, top_k=5,
        equipment_name=None, manufacturer=None, model_number=None
    ):
        query = np.asarray(query_embedding, dtype=np.float32)
        query_norm = np.linalg.norm(query)

        if query_norm == 0:
            raise ValueError("Query embedding cannot be zero")

        filters = []
        parameters = []

        for column, value in [
            ("equipment_name", equipment_name),
            ("manufacturer", manufacturer),
            ("model_number", model_number)
        ]:
            if value:
                filters.append(f"LOWER({column}) = LOWER(?)")
                parameters.append(value.strip())

        sql = """
            SELECT manual_name, page_number, chunk_text,
                   embedding, dimension
            FROM document_chunks
        """

        if filters:
            sql += " WHERE " + " AND ".join(filters)

        with sqlite3.connect(self.db_path) as connection:
            rows = connection.execute(sql, parameters).fetchall()

        results = []

        for manual, page, content, blob, dimension in rows:
            if dimension != len(query):
                continue

            vector = np.frombuffer(blob, dtype=np.float32)
            vector_norm = np.linalg.norm(vector)

            if vector_norm == 0:
                continue

            score = float(
                np.dot(query, vector) / (query_norm * vector_norm)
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

    def list_manuals(self):
        with sqlite3.connect(self.db_path) as connection:
            connection.row_factory = sqlite3.Row

            rows = connection.execute("""
                SELECT manual_name, equipment_name, manufacturer,
                       model_number, COUNT(*) AS total_chunks,
                       COUNT(DISTINCT page_number) AS total_pages
                FROM document_chunks
                GROUP BY manual_name, equipment_name,
                         manufacturer, model_number
                ORDER BY manual_name
            """).fetchall()

        return [dict(row) for row in rows]

    def delete_manual(
        self, manual_name, equipment_name, manufacturer, model_number
    ):
        conditions = ["manual_name = ?"]
        values = [manual_name]

        for column, value in [
            ("equipment_name", equipment_name),
            ("manufacturer", manufacturer),
            ("model_number", model_number)
        ]:
            if value is None:
                conditions.append(f"{column} IS NULL")
            else:
                conditions.append(f"{column} = ?")
                values.append(value)

        query = (
            "DELETE FROM document_chunks WHERE "
            + " AND ".join(conditions)
        )

        with sqlite3.connect(self.db_path) as connection:
            cursor = connection.execute(query, values)
            connection.commit()

            return {
                "deleted_chunks": cursor.rowcount,
                "status": (
                    "success" if cursor.rowcount > 0 else "not_found"
                )
            }