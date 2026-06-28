from workflow import app

def run_query(customer_id: str, query_text: str, name: str = None):
    config = {"configurable": {"thread_id": customer_id}}
    initial_state = {
        "customer_id": customer_id,
        "customer_name": name,
        "current_query": query_text,
        "history_requested": False,
        "is_high_risk": False,
        "approval_status": "None"
    }
    
    print(f"\n" + "="*60)
    print(f"📥 INPUT QUERY: '{query_text}' (User ID: {customer_id})")
    print("="*60)
    
    for event in app.stream(initial_state, config):
        for node, state in event.items():
            print(f"⚙️ [{node}] Finished Processing...")

    # Validate if graph hit a Human-in-the-Loop breakpoint
    snapshot = app.get_state(config)
    
    if snapshot.next:
        print("\n⚠️  [HITL Alert] High-Risk Request Detected! Execution Interrupted.")
        print("👤 [Supervisor Action Required] Reviewing Request...")
        print("✅ [Supervisor Decision] APPROVED.")
        
        # Inject the supervisor state mutation payload manually
        app.update_state(config, {"approval_status": "Approved"}, as_node="HumanReview")
        
        # Resume the state execution stream
        for event in app.stream(None, config):
            for node, state in event.items():
                print(f"⚙️ [{node}] Resumed & Completed Processing...")
                
    final_snapshot = app.get_state(config)
    print(f"\n📢 FINAL CUSTOMER RESPONSE:\n{final_snapshot.values.get('final_response')}")

if __name__ == "__main__":
    print("🚀 Starting ABC Technologies AI cloud System (Gemini-Powered)...")
    
    # Query 1: Sales
    run_query("cust_101", "What are the pricing plans available for your software?", "David")
    
    # Query 2: Account
    run_query("cust_102", "I forgot my account password.")
    
    # Query 3: Technical Support
    run_query("cust_103", "My application crashes whenever I upload a file.")
    
    # Query 4: Billing + Human Approval Workflow
    run_query("cust_101", "I need a refund for my annual subscription.", "David")
    
    # Query 5: Memory Recall
    run_query("cust_101", "What was my previous support issue?", "David")