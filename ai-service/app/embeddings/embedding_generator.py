import json
import urllib.request
import urllib.error


class EmbeddingGenerator:
    MODEL_NAME = "nomic-embed-text"
    API_URL = "http://localhost:11434/api/embeddings"

    def generate_embeddings(self, texts: list) -> list:
        embeddings = []

        for text in texts:
            payload = {
                "model": self.MODEL_NAME,
                "prompt": text
            }

            request = urllib.request.Request(
                self.API_URL,
                data=json.dumps(payload).encode("utf-8"),
                headers={"Content-Type": "application/json"},
                method="POST"
            )

            try:
                with urllib.request.urlopen(request, timeout=120) as response:
                    result = json.loads(response.read().decode("utf-8"))

                embeddings.append(result["embedding"])

            except (urllib.error.URLError, KeyError) as error:
                raise RuntimeError(
                    f"Embedding generation failed: {error}"
                )

        return embeddings

    def get_embedding_dimension(self) -> int:
        embedding = self.generate_embeddings(["MACHINEX-AI test"])
        return len(embedding[0])