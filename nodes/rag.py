from state import SupportState

MOCK_KNOWLEDGE_BASE = {
    "Sales": "Pricing Guide & FAQ: We offer basic ($19/mo), Pro ($49/mo), and Enterprise ($199/mo) plans.",
    "Technical": "Technical Manual: File upload crashes are often resolved by checking memory limits or updating to client v2.1.",
    "Billing": "Company Policy: Refund requests must be made within 14 days of purchase and require supervisor approval.",
    "Account": "FAQ Document: Passwords can be reset via the 'Forgot Password' link on the login dashboard."
}

def rag_retrieval_node(state: SupportState) -> dict:
    intent = state.get("intent")
    context = MOCK_KNOWLEDGE_BASE.get(intent, "General FAQ Document Context.")
    return {"retrieved_context": context}