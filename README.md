# 🤖 AI-Powered Customer Support Automation System

## Overview

This project is an **AI-Powered Customer Support Automation System** built using **LangGraph**. It automates customer support by classifying customer queries, routing them to specialized support agents, retrieving information from a knowledge base using **Retrieval-Augmented Generation (RAG)**, maintaining conversation history with **SQLite Memory**, and handling high-risk requests through a **Human-in-the-Loop (HITL)** approval workflow.

The system was developed to satisfy the assignment requirements for building an intelligent multi-agent customer support system.

---

# Features

* Intent Classification
* LangGraph Workflow
* Conditional Routing
* Multi-Agent Architecture
* Retrieval-Augmented Generation (RAG)
* SQLite Conversation Memory
* Human-in-the-Loop Approval
* Supervisor Agent
* Professional Customer Response Generation

---

# Technologies Used

* Python 3.x
* LangGraph
* LangChain
* Google Gemini
* ChromaDB
* SQLite
* Google Generative AI Embeddings
* PyPDF
* python-dotenv

---

# Project Structure

```
Agentic_AI_ASS_2/
│
├── nodes/
│   ├── classifier.py
│   ├── agents.py
│   ├── rag.py
│   ├── supervisor.py
│   ├── human_review.py
│   └── __init__.py
│
├── documents/
│   ├── Company_Policy.pdf
│   ├── Pricing_Guide.pdf
│   ├── Technical_Manual.pdf
│   └── FAQ.pdf
│
├── config.py
├── database.py
├── workflow.py
├── state.py
├── main.py
├── requirements.txt
├── README.md
└── memory.db
```

---

# System Workflow

```
                Customer Query
                       │
                       ▼
            Intent Classification
                       │
                       ▼
              Conditional Routing
      ┌────────────┼────────────┐
      ▼            ▼            ▼
   Sales      Technical      Billing
                                │
                                ▼
                       Human Approval
      ┌────────────┼────────────┐
      ▼            ▼            ▼
   Account       Supervisor   Memory
                       │
                       ▼
                Final Response
```

---

# Support Departments

### Sales

* Product Information
* Pricing Plans
* Subscription Details

### Technical Support

* Login Issues
* Installation Problems
* Application Errors
* Configuration Issues

### Billing

* Payment Issues
* Refund Requests
* Invoice Queries

### Account

* Password Reset
* Profile Updates
* Account Activation
* Account Deactivation

---

# Knowledge Base

The system retrieves information from the following documents using Retrieval-Augmented Generation (RAG):

* Company Policy
* Pricing Guide
* Technical Manual
* FAQ

---

# Human-in-the-Loop Approval

The following requests require supervisor approval before a response is sent:

* Refund Requests
* Subscription Cancellation
* Account Closure
* Compensation Requests
* Escalation to Management

The workflow pauses execution until approval is provided.

---

# SQLite Memory

The application stores customer conversations using SQLite.

Example:

**Customer**

```
My name is David.
I have a billing issue.
```

Later:

**Customer**

```
What was my previous support issue?
```

System Response:

```
Your previous interaction was a Billing Query regarding an annual subscription refund request.
```

---

# Sample Demonstration Queries

### Sales

```
What are the pricing plans available for your software?
```

### Account

```
I forgot my account password.
```

### Technical

```
My application crashes whenever I upload a file.
```

### Billing

```
I need a refund for my annual subscription.
```

### Memory

```
What was my previous support issue?
```

---

# Installation

## Clone the repository

```bash
git clone https://github.com/<your-username>/Agentic_AI_ASS_2.git
```

## Move into the project

```bash
cd Agentic_AI_ASS_2
```

## Install dependencies

```bash
pip install -r requirements.txt
```

## Create a `.env` file

```
GOOGLE_API_KEY=YOUR_API_KEY
```

## Run the project

```bash
python main.py
```

---

# Sample Execution

```
Customer Query
        │
        ▼
Intent Classification
        │
        ▼
Department Routing
        │
        ▼
RAG Retrieval
        │
        ▼
Support Agent
        │
        ▼
Human Approval (if required)
        │
        ▼
Supervisor Validation
        │
        ▼
Final Customer Response
```

---

# Assignment Tasks Covered

* LangGraph Workflow Design
* State Management
* Intent Classification
* Conditional Routing
* Specialized Support Agents
* Retrieval-Augmented Generation (RAG)
* SQLite Conversation Memory
* Human-in-the-Loop Approval
* Supervisor Agent
* Demonstration using Sample Queries

---

# Future Improvements

* Streamlit Web Interface
* User Authentication
* Multi-language Support
* Email and Chat Integration
* Advanced Conversation Analytics
* Cloud Database Integration

---

# License

This project was developed for educational purposes as part of an academic assignment.
