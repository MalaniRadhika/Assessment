from langgraph.graph import (
    StateGraph,
    START,
    END
)

from schemas.auth_schema import RAGState




from services.rag_implmenation import validate_session ,load_history ,should_rewrite,rewrite_query,vector_node,bm25_node,merge_node,rerank_node,build_context_node,answer_node ,citation_node,save_chat_node

graph = StateGraph(RAGState)

graph.add_node(
    "validate",
    validate_session
)

graph.add_node(
    "history",
    load_history
)

graph.add_node(
    "decide",
    should_rewrite
)

graph.add_node(
    "rewrite",
    rewrite_query
)

graph.add_node(
    "vector",
    vector_node
)

graph.add_node(
    "bm25",
    bm25_node
)

graph.add_node(
    "merge",
    merge_node
)

graph.add_node(
    "rerank",
    rerank_node
)

graph.add_node(
    "context",
    build_context_node
)

graph.add_node(
    "answer",
    answer_node
)

graph.add_node(
    "citations",
    citation_node
)

graph.add_node(
    "save",
    save_chat_node
)

def route_after_decision(state):

    if state["use_rewrite"]:
        return "rewrite"

    return "vector"


graph.add_edge(
    START,
    "validate"
)

graph.add_edge(
    "validate",
    "history"
)

graph.add_edge(
    "history",
    "decide"
)

graph.add_conditional_edges(
    "decide",
    route_after_decision,
    {
        "rewrite": "rewrite",
        "vector": "vector"
    }
)

graph.add_edge(
    "rewrite",
    "vector"
)

graph.add_edge(
    "vector",
    "bm25"
)

graph.add_edge(
    "bm25",
    "merge"
)

graph.add_edge(
    "merge",
    "rerank"
)

graph.add_edge(
    "rerank",
    "context"
)

graph.add_edge(
    "context",
    "answer"
)

graph.add_edge(
    "answer",
    "citations"
)

graph.add_edge(
    "citations",
    "save"
)

graph.add_edge(
    "save",
    END
)


app_graph = graph.compile()