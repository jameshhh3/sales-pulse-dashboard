import os


def build_rag_tool():
    """
    Enable OpenAI File Search after a vector store has been created and populated.
    Until OPENAI_VECTOR_STORE_ID is configured, the API works in analytics-only mode.
    """
    vector_store_id = os.getenv("OPENAI_VECTOR_STORE_ID")
    if not vector_store_id:
        return []

    return [{
        "type": "file_search",
        "vector_store_ids": [vector_store_id],
    }]
