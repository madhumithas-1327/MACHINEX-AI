MACHINEX-AI

Contextualized Industrial Field Repair Intelligence Platform

HACKDAY 2.0 | Industry 4.0 & Manufacturing | IND02

1. Project Overview

MACHINEX-AI is an AI-powered industrial maintenance support platform designed to assist field technicians in identifying equipment-related issues and retrieving relevant repair guidance from technical manuals.

The platform combines equipment management, PDF manual processing, semantic search and Retrieval-Augmented Generation (RAG) to deliver contextual, evidence-based maintenance assistance.

Its primary goal is to reduce the time technicians spend searching through disconnected technical documentation across different machinery models and generations.

2. Problem Statement

Field technicians often struggle to locate relevant troubleshooting information because industrial manuals are distributed across different equipment models, manufacturers and generations.

This leads to:

- Time-consuming manual searches.
- Difficulty identifying model-specific procedures.
- Disconnected technical documentation.
- Delays in maintenance decision-making.

3. Proposed Solution

MACHINEX-AI provides a centralized intelligent platform that:

- Maintains equipment information.
- Accepts and processes technical PDF manuals.
- Extracts and indexes manual content.
- Retrieves relevant passages using semantic similarity.
- Uses AI to generate contextual responses.
- Provides source manual names and page references.
- Filters retrieval using equipment model information.

4. Key Implemented Features

- Equipment Management
- Technical PDF Manual Upload
- PDF Text Extraction
- Manual Chunking and Embedding
- Semantic Manual Search
- Retrieval-Augmented Generation (RAG)
- AI-Based Maintenance Assistance
- Equipment-Specific Manual Retrieval
- Model-Based Retrieval Isolation
- Source-Based Citations
- Manual Library Listing and Deletion
- Equipment Context Integration

5. Technology Stack

Frontend

- React.js
- Vite
- Axios
- Tailwind CSS
- Recharts

Backend

- Java 21
- Spring Boot
- Spring Data JPA
- Spring Security
- MySQL

AI Service

- Python
- FastAPI
- PyPDF
- Ollama
- Qwen 2.5 3B
- Nomic Embed Text
- NumPy
- SQLite
- Semantic Search
- Retrieval-Augmented Generation

Databases

- MySQL – Equipment management
- SQLite – Vector and document chunk storage

6. System Architecture

The platform consists of three main services:

1. React frontend – User interface and equipment interaction.
2. Spring Boot backend – Equipment management and database integration.
3. FastAPI AI service – PDF ingestion, embeddings, retrieval and AI response generation.

AI Processing Workflow

User Question → Equipment Context → Manual Retrieval → Relevant Context → LLM Processing → AI Response with Sources

7. Project Structure

MACHINEX-AI/
│
├── frontend/
├── backend/
├── ai-service/
│   ├── app/
│   │   ├── ingestion/
│   │   ├── retrieval/
│   │   ├── rag/
│   │   ├── embeddings/
│   │   └── citations/
│   ├── vector_store.db
│   └── requirement.txt
│
├── database/
├── sample-manuals/
├── reports/
├── tests/
├── .env.example
├── .gitignore
└── README.md

8. Running the Project Locally

Prerequisites

- Java 21
- Python 3.13
- Node.js and npm
- MySQL 8
- Ollama

Step 1: Start Ollama

Ensure Ollama is running and the required models are available:

ollama run qwen2.5:3b

For embeddings, ensure "nomic-embed-text" is available.

Step 2: Start the Backend

cd backend
mvnw.cmd spring-boot:run

Backend:

"http://localhost:8080"

Step 3: Start the AI Service

cd ai-service
.venv\Scripts\activate
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000

AI API documentation:

"http://127.0.0.1:8000/docs"

Step 4: Start the Frontend

Open another terminal:

cd frontend
npm install
npm run dev

Frontend:

"http://localhost:5173"

Configure the required environment variables and database settings before starting the services.

9. Testing and Validation

The following functionality has been tested locally:

- Backend health endpoint.
- Equipment API.
- Equipment-specific manual upload.
- PDF ingestion and indexing.
- Semantic retrieval.
- Model-specific retrieval isolation.
- AI-generated maintenance responses.
- Source manual and page references.
- Manual library listing and deletion.

10. Safety and Reliability

MACHINEX-AI is designed as a maintenance support tool.

AI-generated guidance should be verified against approved manufacturer documentation. Actual repair decisions and maintenance activities must be handled by authorized personnel following approved safety procedures.

11. Future Enhancements

- Multi-generation machinery comparison.
- Repair history and maintenance tracking.
- Advanced analytics dashboard.
- Role-based authentication.
- Expanded equipment compatibility.
- Cloud deployment and scalable AI infrastructure.

12. Project Objective

To develop an intelligent industrial field repair assistant that reduces documentation search time and provides contextual, evidence-based maintenance guidance through AI and technical manual retrieval.

---

Project: MACHINEX-AI
Hackathon: HACKDAY 2.0
Challenge: IND02 – Contextualized Field Repair Intelligence for Multi-Generational Machinery