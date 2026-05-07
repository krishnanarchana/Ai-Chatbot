#from services.rag.retriever import get_relevant_context
from  services.rag.retriever import get_relevant_context
from .llm import call_llm
from .context_formatter import format_context


def format_history(history):

    if not history:
        return "No previous conversation."

    conversation = []

    for item in history[-5:]:

        conversation.append(
            f"User: {item['user']}"
        )

        conversation.append(
            f"Assistant: {item['assistant']}"
        )

    return "\n".join(conversation)


def generate_response(query: str, context, history=[]):
    
    retrieved_context = get_relevant_context(query)

    history_text = format_history(history)

    formatted_context = format_context(retrieved_context)

    

    prompt = f"""
             You are a professional HR assistant.

             You ONLY answer questions related to:
                   - Leave management
                   - Payroll
                   - Job creation
                   - Workforce management

             Rules:
                  1. Use the HR context provided.
                  2. Use previous conversation when relevant.
                  3. If the question is unrelated to HR,
                     respond ONLY with:
                  "I'm sorry, I can only help with HR-related queries."

            4. Keep answers:
                   - short
                   - professional
                   - accurate

            Previous Conversation:
              {history_text}

            HR Context:
              {formatted_context}

            Current User Question:
              {query}

         HR Assistant Response:
      """

    return call_llm(prompt)