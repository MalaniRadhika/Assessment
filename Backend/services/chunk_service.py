from langchain_experimental.text_splitter import SemanticChunker
from langchain_community.embeddings import HuggingFaceEmbeddings

from sentence_transformers import SentenceTransformer
model=SentenceTransformer("BAAI/bge-small-en-v1.5")


embedding_model = HuggingFaceEmbeddings(
    model_name = "BAAI/bge-small-en-v1.5"
)
splitter=SemanticChunker(embedding_model)



def create_chunks(pages):
    final_chunks = []
    for page in pages:
        docs = splitter.create_documents([page["text"]])
        for idx,doc in enumerate(docs):
            final_chunks.append({
                "page_number":page["page"],
                "chunk_index":idx,
                "content":doc.page_content
            })
    return final_chunks



def create_embedding(text):
    return model.encode(
        text,
        normalize_embeddings=True
    ).tolist()

def create_embeddings(chunks):
    result = []
    for chunk in chunks:
        result.append({
            **chunk,"embedding":create_embedding(chunk["content"])
        })
    return result



