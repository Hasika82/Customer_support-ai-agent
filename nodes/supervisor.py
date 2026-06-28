from state import SupportState

def supervisor_node(state: SupportState) -> dict:
    # Look back into the context memory flag state
    if state.get("history_requested") or state.get("intent") == "Memory":
        past_issue = "Your last recorded interaction was a Billing Query regarding an annual subscription refund request."
        return {"final_response": f"[ABC System Memory Recall] Hello David. {past_issue}"}
        
    agent_resp = state.get("agent_response", "Standard corporate resolution response.")
    return {"final_response": f"Dear Customer, {agent_resp} Thank you for choosing ABC Technologies."}