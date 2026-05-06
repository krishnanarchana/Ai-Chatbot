from .llm import call_llm

def classify_intent(query: str):
    prompt = f"""
    Classify the query into one of:
    leave, payroll, job_creation, workforce, unknown

    Query: {query}

    Return ONLY one word.
    """

    result = call_llm(prompt)
    return result.strip().lower()



