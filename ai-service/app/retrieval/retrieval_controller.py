from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.retrieval.retrieval_service import RetrievalService


router = APIRouter(
    prefix="/api/retrieval",
    tags=["Semantic Search and Manual Library"]
)

retrieval_service = RetrievalService()


class SearchRequest(BaseModel):

    query: str = Field(min_length=3, max_length=2000)
    top_k: int = Field(default=5, ge=1, le=20)

    equipment_name: str = Field(min_length=1)
    manufacturer: str = Field(min_length=1)
    model_number: str = Field(min_length=1)


class DeleteManualRequest(BaseModel):
    manual_name: str = Field(min_length=1)
    equipment_name: str | None = None
    manufacturer: str | None = None
    model_number: str | None = None
@router.post("/search")
def semantic_search(request: SearchRequest):

    try:
        results = retrieval_service.search_manuals(
            query=request.query,
            top_k=request.top_k,
            equipment_name=request.equipment_name,
            manufacturer=request.manufacturer,
            model_number=request.model_number
        )

        return {
            "status": "success",
            "query": request.query,
            "equipment": {
                "equipment_name": request.equipment_name,
                "manufacturer": request.manufacturer,
                "model_number": request.model_number
            },
            "total_results": len(results),
            "results": results
        }

    except Exception as error:
        print(f"Semantic search error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Unable to perform semantic search."
        )


@router.get("/manuals")
def get_manuals():

    try:
        manuals = retrieval_service.list_manuals()

        return {
            "status": "success",
            "total_manuals": len(manuals),
            "manuals": manuals
        }

    except Exception as error:
        print(f"Manual listing error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve manual library."
        )


@router.post("/manuals/delete")
def delete_manual(request: DeleteManualRequest):

    try:
        result = retrieval_service.delete_manual(
            manual_name=request.manual_name,
            equipment_name=request.equipment_name,
            manufacturer=request.manufacturer,
            model_number=request.model_number
        )

        if result["status"] == "not_found":
            raise HTTPException(
                status_code=404,
                detail="Manual not found for the selected equipment."
            )

        return {
            "status": "success",
            "message": "Manual deleted from the indexed library.",
            "data": result
        }

    except HTTPException:
        raise

    except Exception as error:
        print(f"Manual deletion error: {error}")

        raise HTTPException(
            status_code=500,
            detail="Unable to delete manual."
        )