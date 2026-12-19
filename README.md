MACHINEX-AI



Contextualized Industrial Field Repair Intelligence



MACHINEX-AI is an AI-powered industrial maintenance support platform designed to help technicians understand equipment faults and identify suitable repair procedures using technical manuals and contextual information.



Key Features



\- Equipment Management

\- Technical Manual Upload

\- PDF Manual Processing

\- AI-Based Fault Diagnosis

\- Context-Aware Repair Recommendations

\- Retrieval-Augmented Generation (RAG)

\- Source-Based Citations

\- Repair Procedure Comparison



Technology Stack



Frontend



\- React.js

\- Vite

\- Tailwind CSS

\- Axios

\- Recharts



Backend



\- Java 21

\- Spring Boot

\- Spring Data JPA

\- Spring Security

\- MySQL



AI Service



\- Python

\- FastAPI

\- PyPDF

\- FAISS (planned)

\- Embeddings and RAG (planned)



Database



\- MySQL 8



Project Structure



MACHINEX-AI/

├── frontend/

├── backend/

├── ai-service/

├── database/

├── sample-manuals/

├── reports/

├── tests/

├── .env.example

├── .gitignore

└── README.md



Running the Project



Backend



cd backend

mvnw.cmd spring-boot:run



Frontend



cd frontend

npm run dev



AI Service



cd ai-service

python -m uvicorn app.main:app --reload --port 8000



Development Status



The backend equipment management module and basic AI service are implemented. Manual ingestion, embeddings, retrieval, RAG, citations, and repair comparison are planned for development.



Project Objective



To develop an intelligent industrial field repair assistant that provides contextual, evidence-based maintenance guidance using technical documentation.

