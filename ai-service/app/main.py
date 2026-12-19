from fastapi.middleware.cors import CORSMiddleware
from app.rag.rag_controller import router as rag_router
from app.retrieval.retrieval_controller import router as retrieval_router
from fastapi import FastAPI

from app.ingestion.ingestion_controller import router as ingestion_router


app = FastAPI(
    title="MACHINEX-AI",
    description="Contextualized Industrial Field Repair Intelligence",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "application": "MACHINEX-AI",
        "status": "UP",
        "message": "AI service is running successfully"
    }


@app.get("/health")
def health():
    return {
        "status": "UP",
        "service": "MACHINEX-AI AI Service"
    }


# Register PDF ingestion API
app.include_router(ingestion_router)
app.include_router(retrieval_router)
app.include_router(rag_router)