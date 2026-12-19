from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.retrieval.retrieval_service import RetrievalService

router = APIRouter(
    prefix="/api/retrieval",
    tags=["Semantic Search"]
)

retrieval_service = RetrievalService()


class SearchRequest(BaseModel):
    query: str = Field(min_length=3)
    top_k: int = Field(default=5, ge=1, le=20)


@router.post("/search")
def semantic_search(request: SearchRequest):

    try:
        results = retrieval_service.search_manuals(
            request.query,
            request.top_k
        )

        return {
            "status": "success",
            "query": request.query,
            "total_results": len(results),
            "results": results
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )