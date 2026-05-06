from .llm import call_llm


def generate_response(query: str, context):
    prompt = f"""
     You are an HR assistant.

     Only answer HR-related questions:
          - Leave
          - Payroll
          - Job creation
          - Workforce management

    User question:
       {query}

    Context:
       {context}

    If the question is NOT related to HR, respond with:
    "I'm sorry, I can only help with HR-related queries."

    Keep the answer short and professional.
    """
    

    return call_llm(prompt)