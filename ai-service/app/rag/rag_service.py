from app.retrieval.retrieval_service import RetrievalService
from app.rag.llm_service import LLMService


class RAGService:

    def __init__(self):
        self.retrieval_service = RetrievalService()
        self.llm_service = LLMService()

    def generate_answer(
        self,
        question: str,
        top_k: int = 5,
        equipment_name=None,
        manufacturer=None,
        model_number=None
    ):

        if not all([
            equipment_name,
            manufacturer,
            model_number
        ]):
            return {
                "status": "invalid_equipment",
                "question": question,
                "answer": "Please select equipment with complete manufacturer and model details.",
                "sources": []
            }

        results = self.retrieval_service.search_manuals(
            query=question,
            top_k=top_k,
            equipment_name=equipment_name,
            manufacturer=manufacturer,
            model_number=model_number
        )

        if not results:
            return {
                "status": "no_evidence",
                "question": question,
                "answer": "No relevant information was found for this equipment model in the uploaded manuals.",
                "sources": []
            }

        unique_results = []
        seen_sources = set()

        for item in results:
            source_key = (
                item["manual_name"],
                item["page_number"]
            )

            if source_key not in seen_sources:
                seen_sources.add(source_key)
                unique_results.append(item)

        llm_result = self.llm_service.generate_answer(
            question,
            unique_results
        )

        return {
            "status": "success",
            "question": question,
            "equipment": {
                "equipment_name": equipment_name,
                "manufacturer": manufacturer,
                "model_number": model_number
            },
            "answer": llm_result["answer"],
            "sources": [
                {
                    "manual_name": item["manual_name"],
                    "page_number": item["page_number"],
                    "similarity_score": item["similarity_score"]
                }
                for item in unique_results
            ]
        }