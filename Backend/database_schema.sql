-- ==========================================
-- Enable pgvector
-- ==========================================

CREATE EXTENSION IF NOT EXISTS vector;

-- ==========================================
-- USERS
-- ==========================================

CREATE TABLE users (
    id VARCHAR PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ==========================================
-- CORPUS
-- ==========================================

CREATE TABLE corpus (
    id VARCHAR PRIMARY KEY,
    user_id VARCHAR NOT NULL,
    name VARCHAR NOT NULL,

    CONSTRAINT fk_corpus_user
        FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE CASCADE
);

-- ==========================================
-- DOCUMENTS
-- ==========================================

CREATE TABLE documents (
    id VARCHAR PRIMARY KEY,
    corpus_id VARCHAR NOT NULL,
    filename VARCHAR NOT NULL,
    file_url VARCHAR NOT NULL,

    CONSTRAINT fk_document_corpus
        FOREIGN KEY (corpus_id)
        REFERENCES corpus(id)
        ON DELETE CASCADE
);

-- ==========================================
-- DOCUMENT CHUNKS
-- ==========================================

CREATE TABLE document_chunks (
    id VARCHAR PRIMARY KEY,
    corpus_id VARCHAR NOT NULL,
    document_id VARCHAR NOT NULL,

    page_number INTEGER,
    chunk_index INTEGER,

    chunk_text TEXT NOT NULL,

    CONSTRAINT fk_chunk_corpus
        FOREIGN KEY (corpus_id)
        REFERENCES corpus(id)
        ON DELETE CASCADE,

    CONSTRAINT fk_chunk_document
        FOREIGN KEY (document_id)
        REFERENCES documents(id)
        ON DELETE CASCADE
);

-- ==========================================
-- DOCUMENT EMBEDDINGS
-- ==========================================

CREATE TABLE document_embeddings (
    id VARCHAR PRIMARY KEY,

    corpus_id VARCHAR NOT NULL,
    document_id VARCHAR NOT NULL,
    chunk_id VARCHAR NOT NULL,

    filename VARCHAR NOT NULL,

    page_number INTEGER NOT NULL,
    chunk_index INTEGER NOT NULL,

    content TEXT NOT NULL,

    embedding VECTOR(384),

    CONSTRAINT fk_embedding_corpus
        FOREIGN KEY (corpus_id)
        REFERENCES corpus(id)
        ON DELETE CASCADE,

    CONSTRAINT fk_embedding_document
        FOREIGN KEY (document_id)
        REFERENCES documents(id)
        ON DELETE CASCADE,

    CONSTRAINT fk_embedding_chunk
        FOREIGN KEY (chunk_id)
        REFERENCES document_chunks(id)
        ON DELETE CASCADE
);

-- ==========================================
-- CHAT SESSIONS
-- ==========================================

CREATE TABLE chat_sessions (
    id VARCHAR PRIMARY KEY,

    corpus_id VARCHAR NOT NULL,
    user_id VARCHAR NOT NULL,

    CONSTRAINT fk_session_corpus
        FOREIGN KEY (corpus_id)
        REFERENCES corpus(id)
        ON DELETE CASCADE,

    CONSTRAINT fk_session_user
        FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE CASCADE
);

-- ==========================================
-- CHAT MESSAGES
-- ==========================================

CREATE TABLE chat_messages (
    id VARCHAR PRIMARY KEY,

    session_id VARCHAR NOT NULL,

    role VARCHAR NOT NULL,

    message TEXT NOT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_message_session
        FOREIGN KEY (session_id)
        REFERENCES chat_sessions(id)
        ON DELETE CASCADE
);

-- ==========================================
-- PERFORMANCE INDEXES
-- ==========================================

CREATE INDEX idx_corpus_user
ON corpus(user_id);

CREATE INDEX idx_documents_corpus
ON documents(corpus_id);

CREATE INDEX idx_chunks_document
ON document_chunks(document_id);

CREATE INDEX idx_chunks_corpus
ON document_chunks(corpus_id);

CREATE INDEX idx_embeddings_corpus
ON document_embeddings(corpus_id);

CREATE INDEX idx_chat_sessions_user
ON chat_sessions(user_id);

CREATE INDEX idx_chat_sessions_corpus
ON chat_sessions(corpus_id);

CREATE INDEX idx_chat_messages_session
ON chat_messages(session_id);

-- ==========================================
-- VECTOR INDEX (pgvector)
-- ==========================================

CREATE INDEX idx_document_embeddings_vector
ON document_embeddings
USING ivfflat (embedding vector_cosine_ops)
WITH (lists = 100);