from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.rag.rag_service import RAGService


router = APIRouter(
    prefix="/api/rag",
    tags=["AI Repair Intelligence"]
)

rag_service = RAGService()


class QuestionRequest(BaseModel):

    question: str = Field(
        min_length=5,
        max_length=2000
    )

    top_k: int = Field(
        default=3,
        ge=1,
        le=10
    )

    equipment_name: str = Field(min_length=1)
    manufacturer: str = Field(min_length=1)
    model_number: str = Field(min_length=1)


@router.post("/ask")
def ask_question(request: QuestionRequest):

    try:
        return rag_service.generate_answer(
            question=request.question,
            top_k=request.top_k,
            equipment_name=request.equipment_name,
            manufacturer=request.manufacturer,
            model_number=request.model_number
        )

    except Exception as error:
        print(f"RAG API error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Unable to generate the repair intelligence response."
        )