# Domain Knowledge Co-Pilot Backend

## Overview

Domain Knowledge Co-Pilot is a Retrieval Augmented Generation (RAG) system that enables users to build private knowledge repositories from PDF documents and interact with them using natural language.

The application supports:

- User Authentication (JWT)
- Corpus Management
- PDF Upload & Processing
- Semantic Chunking
- Vector Embeddings
- Hybrid Retrieval (Vector + BM25)
- Query Rewriting
- Multi-turn Conversations
- Cross-Encoder Reranking
- Citation-Based Answers

The objective is to allow users to query their own document collections and receive grounded answers with references to the original source pages.

---

# Features

## Authentication

- User Registration
- User Login
- JWT Authentication
- Protected Endpoints
- Argon2 Password Hashing

## Corpus Management

- Create Corpus
- List Corpora
- Delete Corpus
- User-specific Data Isolation

## Document Processing

- PDF Upload
- Text Extraction using PyMuPDF
- Semantic Chunking
- Embedding Generation
- Vector Storage

## Conversational RAG

- Session-Based Chat
- Chat History Persistence
- Follow-Up Question Understanding
- Query Rewriting

## Hybrid Retrieval

- Semantic Search using pgvector
- BM25 Keyword Search
- Hybrid Result Merging

## Reranking

- Cross Encoder Reranking
- Top-K Context Selection

## Explainability

- Source Citations
- Page-Level References
- Retrieved Chunk Preview

---

# Technology Stack

## Backend

- FastAPI
- Python
- SQLAlchemy
- Pydantic

## Database

- PostgreSQL
- Supabase
- pgvector

## LLM

- Ollama
- Llama 3.2

## Embedding Model

- BAAI/bge-small-en-v1.5

## Reranker

- BAAI/bge-reranker-base

## Workflow Orchestration

- LangGraph

## Document Processing

- PyMuPDF
- SemanticChunker

---

# System Architecture

The application follows a Retrieval Augmented Generation (RAG) architecture.

![Architecture Diagram](architecture_diagram.png)

## Architecture Flow

1. User uploads PDF document.
2. FastAPI receives and stores document.
3. PyMuPDF extracts text.
4. Semantic Chunking creates meaningful chunks.
5. Embeddings are generated using BGE-Small.
6. Chunks and vectors are stored in PostgreSQL + pgvector.
7. User asks a question.
8. LangGraph executes retrieval workflow.
9. Hybrid retrieval fetches relevant chunks.
10. Cross Encoder reranks results.
11. Ollama generates grounded answer.
12. Citations are returned with source pages.

---

# LangGraph Workflow

The chat pipeline is implemented using LangGraph.

![LangGraph Workflow](langgraph_workflow.png)

## Workflow Steps

1. Validate Session
2. Load Conversation History
3. Detect Follow-Up Query
4. Rewrite Query (if required)
5. Vector Search
6. BM25 Search
7. Merge Results
8. Rerank Results
9. Build Context
10. Generate Answer
11. Generate Citations
12. Save Conversation

---

# Database Schema

![Database Schema](database_schema.png)

## Core Tables

### users

Stores registered users.

| Column | Description |
|----------|-------------|
| id | User Identifier |
| username | Login Username |
| password_hash | Argon2 Hash |
| created_at | Creation Timestamp |

---

### corpus

Represents a knowledge repository.

| Column | Description |
|----------|-------------|
| id | Corpus ID |
| user_id | Owner |
| name | Corpus Name |

---

### documents

Stores uploaded files.

| Column | Description |
|----------|-------------|
| id | Document ID |
| corpus_id | Parent Corpus |
| filename | Original Filename |
| file_url | Storage Path |

---

### document_chunks

Stores semantic chunks extracted from PDFs.

| Column | Description |
|----------|-------------|
| id | Chunk ID |
| document_id | Parent Document |
| page_number | Source Page |
| chunk_index | Chunk Position |
| chunk_text | Chunk Content |

---

### document_embeddings

Stores vector embeddings.

| Column | Description |
|----------|-------------|
| id | Embedding ID |
| chunk_id | Linked Chunk |
| embedding | Vector |
| filename | Source File |
| page_number | Source Page |

---

### chat_sessions

Stores user chat sessions.

| Column | Description |
|----------|-------------|
| id | Session ID |
| user_id | Owner |
| corpus_id | Associated Corpus |

---

### chat_messages

Stores conversation history.

| Column | Description |
|----------|-------------|
| id | Message ID |
| session_id | Parent Session |
| role | User / Assistant |
| message | Message Content |

---

# Project Structure

```text
Backend
│
├── models
│   ├── user.py
│   ├── corpus.py
│   ├── document.py
│   ├── document_chunk.py
│   ├── document_embeddings.py
│   ├── chat_session.py
│   └── chat_message.py
│
├── routers
│   └── auth.py
│
├── services
│   ├── pdf_service.py
│   ├── chunk_service.py
│   ├── vector_service.py
│   ├── retrieval.py
│   ├── bm25.py
│   ├── rag_implementation.py
│   └── workflow.py
│
├── schemas
│   └── auth_schema.py
│
├── utils
│   ├── security.py
│   └── security_auth.py
│
├── uploads
│
├── main.py
├── config.py
├── database.py
├── requirements.txt
└── README.md
```

---

# API Endpoints

## Authentication

### Register

```
POST /auth/register
```

### Login

```
POST /auth/login
```

---

## Corpus

### Create Corpus

```
POST /auth/corpus
```

### List Corpus

```
GET /auth/corpus
```

### Delete Corpus

```
DELETE /auth/corpus/{corpus_id}
```

### Corpus Details

```
GET /auth/corpus/{corpus_id}
```

---

## Upload

### Upload PDF

```
POST /auth/corpus/{corpus_id}/upload
```

---

## Chat

### Ask Question

```
POST /auth/chat
```

Request:

```json
{
  "corpus_id": "uuid",
  "query": "What is the employee experience?"
}
```

Response:

```json
{
  "answer": "...",
  "citations": [...],
  "retrieved_chunks": [...]
}
```

---

# Environment Variables

Create a `.env` file.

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

# Local Setup

## Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Ollama

```bash
ollama run llama3.2
```

---

## Start FastAPI

```bash
uvicorn main:app --reload
```

---

## Open Swagger

```
http://localhost:8000/docs
```

---

# Design Decisions

### Why Hybrid Retrieval?

Vector search captures semantic meaning while BM25 captures exact keyword matches.

Combining both improves retrieval accuracy.

### Why Query Rewriting?

Follow-up questions often lack context.

Query rewriting converts conversational questions into standalone questions before retrieval.

### Why Reranking?

Initial retrieval may contain noisy chunks.

Cross-encoder reranking improves relevance before context generation.

### Why LangGraph?

LangGraph provides modular workflow orchestration and makes the retrieval pipeline easier to extend.

---

# Limitations

Current version supports:

- PDF files only
- Single-user authentication model
- Local Ollama deployment
- English language optimization

---

# Future Enhancements

- DOCX Support
- Markdown Support
- Streaming Responses
- Role-Based Access Control
- Multi-LLM Support
- Cloud Storage
- Document Versioning
- Cross Corpus Search
- Agentic Retrieval

---

# Author

Radhika Malani

Software Engineer | Generative AI | RAG | Full Stack Development