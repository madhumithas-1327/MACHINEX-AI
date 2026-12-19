import json
import urllib.request
import urllib.error


class LLMService:

    MODEL_NAME = "qwen2.5:3b"
    API_URL = "http://localhost:11434/api/generate"

    def generate_answer(self, question, context):

        context_text = "\n\n".join(
            [
                f"Manual: {item['manual_name']}\n"
                f"Page: {item['page_number']}\n"
                f"Content: {item['text']}"
                for item in context
            ]
        )

        prompt = f"""
You are MACHINEX-AI, an industrial manual-grounded assistant.

RULES:
1. Answer using supplied manual context only.
2. Extract relevant facts from all supplied sections.
3. Reproduce documented required evidence accurately.
4. Never invent measurements, procedures, causes or recommendations.
5. If information is missing, identify what is missing.
6. Do not suggest operating or repairing machinery.
7. Refer hazardous issues to authorized personnel.
8. Keep answers concise and structured.
9. Cite manual filename and page number.

MANUAL CONTEXT:
{context_text}

USER QUESTION:
{question}

Provide a concise answer based strictly on the evidence.
"""

        payload = {
            "model": self.MODEL_NAME,
            "prompt": prompt,
            "stream": False
        }

        request = urllib.request.Request(
            self.API_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        try:
            with urllib.request.urlopen(
                request,
                timeout=180
            ) as response:

                result = json.loads(
                    response.read().decode("utf-8")
                )

            return {
                "status": "success",
                "answer": result.get("response", "")
            }

        except urllib.error.URLError as error:
            raise RuntimeError(
                f"Could not connect to Ollama: {error}"
            )