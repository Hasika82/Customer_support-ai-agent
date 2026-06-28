from langgraph.graph import StateGraph, END
from state import SupportState
from database import get_sqlite_memory
from nodes.classifier import intent_classifier_node
from nodes.rag import rag_retrieval_node
from nodes.agents import sales_agent_node, technical_agent_node, billing_agent_node, account_agent_node
from nodes.human_review import human_review_node
from nodes.supervisor import supervisor_node

workflow = StateGraph(SupportState)

# Add Nodes
workflow.add_node("Classifier", intent_classifier_node)
workflow.add_node("RAG_Retrieval", rag_retrieval_node)
workflow.add_node("SalesAgent", sales_agent_node)
workflow.add_node("TechAgent", technical_agent_node)
workflow.add_node("BillingAgent", billing_agent_node)
workflow.add_node("AccountAgent", account_agent_node)
workflow.add_node("HumanReview", human_review_node)
workflow.add_node("Supervisor", supervisor_node)

# Conditional Routing Map
def route_by_intent(state: SupportState):
    # CRITICAL: If history requested, completely skip RAG and Agents, jump to Supervisor/Memory
    if state.get("history_requested") or state.get("intent") == "Memory":
        return "Supervisor"
    return "RAG_Retrieval"

def route_to_agent(state: SupportState):
    # Standardize string formatting to completely avoid case-matching bugs
    intent = str(state.get("intent", "")).strip().capitalize()
    
    print(f"🤖 [Graph Router] Routing standardized intent: '{intent}'")
    
    if intent == "Sales": 
        return "SalesAgent"
    elif intent == "Technical": 
        return "TechAgent"
    elif intent == "Billing": 
        return "BillingAgent"
    elif intent == "Account": 
        return "AccountAgent"
        
    print(f"⚠️ [Graph Router] Fallback triggered! Defaulting to TechAgent.")
    return "TechAgent"

def route_after_agent(state: SupportState):
    if state.get("is_high_risk"):
        return "HumanReview"
    return "Supervisor"

# Configure Flow Connections
workflow.set_entry_point("Classifier")
workflow.add_conditional_edges("Classifier", route_by_intent)
workflow.add_conditional_edges("RAG_Retrieval", route_to_agent)

workflow.add_conditional_edges("SalesAgent", route_after_agent)
workflow.add_conditional_edges("TechAgent", route_after_agent)
workflow.add_conditional_edges("BillingAgent", route_after_agent)
workflow.add_conditional_edges("AccountAgent", route_after_agent)

workflow.add_edge("HumanReview", "Supervisor")
workflow.add_edge("Supervisor", END)

memory = get_sqlite_memory()

app = workflow.compile(
    checkpointer=memory,
    interrupt_before=["HumanReview"]
)