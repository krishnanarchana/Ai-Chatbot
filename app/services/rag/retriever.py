from .vectorstore import search


def get_relevant_context(query: str):

    results = search(query, top_k=3)

    if not results:
        return "No relevant HR information found."

    return "\n".join(results)

