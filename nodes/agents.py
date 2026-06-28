import config
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from state import SupportState

# Using Llama 3.3 via Groq for high-speed response generation
llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.2)

def generate_agent_response(role: str, state: SupportState) -> dict:
    prompt = ChatPromptTemplate.from_messages([
        ("system", f"You are a helpful {role} agent at ABC Technologies. Resolve the user's issue accurately using ONLY the provided document context: \n{{context}}"),
        ("human", "{query}")
    ])
    chain = prompt | llm
    response = chain.invoke({
        "context": state.get("retrieved_context", ""),
        "query": state["current_query"]
    })
    return {"agent_response": f"[{role} Agent] {response.content.strip()}"}

def sales_agent_node(state: SupportState) -> dict:
    return generate_agent_response("Sales Support", state)

def technical_agent_node(state: SupportState) -> dict:
    return generate_agent_response("Technical Support", state)

def billing_agent_node(state: SupportState) -> dict:
    return generate_agent_response("Billing Support", state)

def account_agent_node(state: SupportState) -> dict:
    return generate_agent_response("Account Support", state)