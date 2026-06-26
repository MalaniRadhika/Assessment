# Domain Knowledge Co-Pilot

## Overview

Domain Knowledge Co-Pilot is a Retrieval-Augmented Generation (RAG) application that enables users to build private knowledge repositories from PDF documents and interact with them using natural language.

The project consists of:

* **Backend** – FastAPI-based RAG system for document processing, retrieval, and answer generation.
* **Frontend** – React.js application for authentication, corpus management, document upload, and conversational chat.

---

# Repository Structure

```text
Assessment/
│
├── Backend/
│   ├── README.md
│   └── ...
│
├── Frontend/
│   ├── README.md
│   └── ...
│
└── README.md
```

---

# Backend

The complete backend documentation is available in `Backend/README.md`.

## Features

* User Authentication (JWT)
* Corpus Management
* PDF Upload & Processing
* Semantic Chunking
* Vector Embeddings
* Hybrid Retrieval (Vector + BM25)
* Query Rewriting
* Multi-turn Conversations
* Cross-Encoder Reranking
* Citation-Based Answers

## Technology Stack

* FastAPI
* Python
* SQLAlchemy
* PostgreSQL
* Supabase
* pgvector
* Ollama
* Llama 3.2
* LangGraph
* PyMuPDF
* SemanticChunker
* BAAI/bge-small-en-v1.5
* BAAI/bge-reranker-base

## Architecture & Database

* System Architecture: `Backend/architecture_diagram.png`
* LangGraph Workflow: `Backend/langgraph_workflow.png`
* Database Schema: `Backend/database_schema.png`

## API Endpoints

### Authentication

```text
POST /auth/register
POST /auth/login
```

### Corpus

```text
POST /auth/corpus
GET /auth/corpus
GET /auth/corpus/{corpus_id}
DELETE /auth/corpus/{corpus_id}
```

### Upload

```text
POST /auth/corpus/{corpus_id}/upload
```

### Chat

```text
POST /auth/chat
```

## Environment Variables

Create a `.env` file with:

```env
DATABASE_URL=
JWT_SECRET=
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
SUPABASE_URL=
SUPABASE_KEY=
OLLAMA_MODEL=llama3.2:latest
EMBEDDING_MODEL=BAAI/bge-small-en-v1.5
```

---

# Frontend

The complete frontend documentation is available in `Frontend/README.md`.

## Features

* User Registration & Login
* JWT Authentication
* Corpus Management
* PDF Upload
* Conversational Chat
* Citation Display
* Chat History

## Technology Stack

* React.js
* JavaScript
* Axios
* CSS3

## Application Flow

1. Register/Login
2. Create Corpus
3. Upload PDF Documents
4. Ask Questions
5. View Citation-Based Responses

---

# Running the Project

## Backend

```bash
cd Backend

python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt

ollama run llama3.2

uvicorn main:app --reload
```

Backend:

```text
http://localhost:8000
```

Swagger:

```text
http://localhost:8000/docs
```

## Frontend

```bash
cd Frontend

npm install

npm start
```

Frontend:

```text
http://localhost:3000
```

---

# Documentation

For complete implementation details, refer to:

* `Backend/README.md`
* `Frontend/README.md`

---

# Author

**Radhika Malani**

Software Engineer | Generative AI | RAG | Full Stack Development
