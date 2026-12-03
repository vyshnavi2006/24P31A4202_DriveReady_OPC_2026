# 🎉 EventEase AI – Smart Event Management Assistant

## 📌 Project Overview

**EventEase AI** is an AI-powered event management assistant designed to simplify the planning and management of birthday parties, weddings, college events, farewell parties, and other celebrations.

It helps customers plan events, estimate budgets, check service availability, manage guests, track expenses, and retrieve event information through a conversational AI interface.

The system uses Large Language Models (LLMs), AI agents, Google Sheets, and Retrieval-Augmented Generation (RAG) to provide intelligent event-planning assistance while keeping the event owner's approval in control of important actions.

## 🎯 Objectives

- Automate common event-planning activities.
- Help customers estimate and manage event budgets.
- Simplify guest and booking management.
- Retrieve event information from Google Sheets.
- Provide accurate answers using an event-planning knowledge base.
- Ensure important booking actions require owner approval.

## ✨ Key Features

### 1. Event Management
- Create and manage birthday, wedding, and college events.
- Retrieve event details using Event IDs.
- Maintain event information systematically.

### 2. Budget Management
- Allocate budgets for different event activities.
- Calculate estimated event expenses.
- Track expenses and remaining budgets.
- Generate budget summaries.

### 3. Catering Estimation
- Estimate catering requirements based on guest count.
- Calculate approximate catering costs.

### 4. Guest Management
- Add and manage event guests.
- Maintain guest information.
- Track invitation status.

### 5. Scheduling
- Manage event dates and schedules.
- Retrieve existing event details.

### 6. Google Sheets Integration
- Store and retrieve event information.
- Maintain guest records.
- Track event expenses.
- Generate complete event summaries.

### 7. RAG-Based Knowledge Retrieval
- Use ChromaDB as a vector database.
- Retrieve relevant information from event-planning FAQs.
- Provide contextual answers to customer questions.

### 8. Human-in-the-Loop Approval
- Prepare booking requests automatically.
- Present important booking details to the owner.
- Wait for explicit approval or rejection.
- Save or execute approved actions only.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM integration and tool handling |
| LangGraph | Agent workflows and state management |
| Groq API | LLM inference |
| GPT-OSS-20B | Language model |
| Pydantic | Structured data validation |
| Google Sheets | Event and booking data storage |
| ChromaDB | Vector database for RAG |
| VS Code | Development environment |
| Git & GitHub | Version control |

## 🏗️ System Architecture

```text
             Customer
                 |
                 v
          EventEase AI
                 |
                 v
       Sales & Support Agent
                 |
       ---------------------
       |         |         |
    Budget    Guest     Event
  Management Management Details
       |
       v
  Google Sheets
       |
       v
  RAG Knowledge Base
       |
       v
   Booking Request
       |
       v
  Owner Approval
       |
     --------
     |      |
    YES     NO
     |      |
     v      v
 Operations Decline
     |
     v
 Save Approved
 Booking Details
     |
     v
   Confirmation
```

## 🔄 How It Works

1. The customer interacts with EventEase AI using natural language.
2. The AI understands the customer's event requirements.
3. Relevant tools retrieve information from Google Sheets.
4. The system calculates budgets and prepares booking details.
5. Pydantic validates structured information.
6. The booking request is presented to the event owner.
7. The owner approves or rejects the request.
8. Only approved actions proceed to the operations stage.
9. The system provides an appropriate response to the customer.

## 📁 Project Structure

```text
EventEase-AI/
│
├── app.py
├── prompts.py
├── tools/
│   └── sheets_tools.py
│
├── knowledge/
│   └── event_planning_faq.txt
│
├── data/
│
├── .env
├── .gitignore
├── requirements.txt
├── README.md
│
└── .venv/
```

*The structure can be updated as additional agents and workflow modules are added.*

## ⚙
