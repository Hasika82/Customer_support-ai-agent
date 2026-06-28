from typing import TypedDict, Optional

class SupportState(TypedDict):
    customer_id: str
    customer_name: Optional[str]
    current_query: str
    intent: Optional[str]         # 'Sales', 'Technical', 'Billing', 'Account', 'Memory'
    is_high_risk: bool            # True for refunds, cancellations, etc.
    retrieved_context: Optional[str]
    history_requested: bool       # Flag if user asks about past interactions
    approval_status: str          # 'Pending', 'Approved', 'Rejected'
    agent_response: Optional[str]
    final_response: Optional[str]