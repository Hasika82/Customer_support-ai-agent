import config # Ensures Groq environment variables are loaded
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from state import SupportState

# Initialize the blazing fast Groq cloud model
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)

def intent_classifier_node(state: SupportState) -> dict:
    query = state["current_query"].lower()
    
    # 1. Immediate Memory Check
    if any(keyword in query for keyword in ["previous issue", "past request", "history", "last time", "previous support"]):
        return {"intent": "Memory", "history_requested": True, "is_high_risk": False}
        
    # 2. Strict Business Logic Hard-Overrides (To prevent LLM classification drift)
    if any(keyword in query for keyword in ["pricing", "plan", "cost", "features", "product info", "available plans"]):
        intent = "Sales"
    elif any(keyword in query for keyword in ["password", "profile", "activate", "account"]):
        intent = "Account"
    else:
        # 3. Fallback to Groq for all other nuance extraction
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a corporate customer support triage AI. Classify the user query into exactly one of these categories: Sales, Technical, Billing, or Account. Reply with only the category word."),
            ("human", "{query}")
        ])
        
        chain = prompt | llm
        try:
            prediction = chain.invoke({"query": query}).content.strip()
            
            intent = "Technical" # Default fallback inside try block
            for option in ["Sales", "Technical", "Billing", "Account"]:
                if option.lower() in prediction.lower():
                    intent = option
                    break
        except Exception:
            intent = "Technical"

    # 4. Guardrail Business Logic Trigger (Human-in-the-loop)
    high_risk_keywords = ["refund", "cancel", "closure", "close my account", "compensation", "escalate"]
    is_high_risk = any(keyword in query for keyword in high_risk_keywords)
    
    return {
        "intent": intent,
        "is_high_risk": is_high_risk,
        "approval_status": "Pending" if is_high_risk else "Approved"
    }