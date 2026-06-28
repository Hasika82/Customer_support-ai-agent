from state import SupportState

def human_review_node(state: SupportState) -> dict:
    if state.get("approval_status") == "Approved":
        return {"agent_response": state.get("agent_response", "") + " (Approved by Human Supervisor)"}
    else:
        return {"final_response": "Your request was declined by a human supervisor.", "approval_status": "Rejected"}