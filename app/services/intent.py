from .llm import call_llm

def is_non_hr_query(query: str):
   q = query.lower()


   return any(word in q for word in [
       "vision", "mission", "history", "weather",
       "food", "movie", "sports"
   ])

def rule_based_intent(query: str):
   q = query.lower()
  
   if any(word in q for word in ["leave", "vacation", "time off"]):
       return "leave"


   if any(word in q for word in ["salary", "payroll", "pay"]):
       return "payroll"


   if any(word in q for word in ["job", "requisition", "hiring"]):
       return "job_creation"


   if any(word in q for word in ["employee", "workforce", "staff"]):
       return "workforce"


   return None

def llm_intent(query: str):
    prompt = f"""
    Classify the query into one of:
    leave, payroll, job_creation, workforce, unknown

    Query: {query}

    Return ONLY one word.
    """

    result = call_llm(prompt)
    return result.strip().lower()

def classify_intent(query: str):
  
   if is_non_hr_query(query):
       return "unknown"
   intent = rule_based_intent(query)


   if intent:
       return intent


   return llm_intent(query)





