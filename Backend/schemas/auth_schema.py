from pydantic import BaseModel , Field

from typing import TypedDict, List, Dict, Any

from typing import TypedDict
from typing import TypedDict, List
class RegisterSchema(BaseModel):
    username:str
    password:str 

class LoginSchema(BaseModel):
    username:str 
    password:str


class CorpusCreate(BaseModel):
    name:str = Field(...,min_length=1 , max_length=100)


class SearchRequest(BaseModel):
    query:str


class QueryRequest(BaseModel):
    question: str
    document_name: str | None = None




from pydantic import BaseModel

class SearchQueryRequest(BaseModel):

    corpus_id: str

    question: str

    session_id: str | None = None

    document_name: str | None = None





class RAGState(TypedDict):

    user_id: str
    session_id: str
    corpus_id: str

    query: str
    history: List

    use_rewrite: bool
    rewritten_query: str

    vector_docs: List
    bm25_docs: List
    merged_docs: List
    reranked_docs: List

    context: str
    answer: str
    citations: List
    retrieved_chunks: list








class ChatRequest(BaseModel):
   
    corpus_id: str
    query: str