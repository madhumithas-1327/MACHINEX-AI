from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

from app.rag.rag_service import RAGService


router = APIRouter(
    prefix="/api/rag",
    tags=["AI Repair Intelligence"]
)

rag_service = RAGService()


class QuestionRequest(BaseModel):
    question: str = Field(min_length=5)
    top_k: int = Field(default=3, ge=1, le=10)

    equipment_name: Optional[str] = None
    manufacturer: Optional[str] = None
    model_number: Optional[str] = None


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
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )