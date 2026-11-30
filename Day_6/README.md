# Day 6 – LangGraph Workflow and Agent Testing | EventEase AI

## 📌 Project Overview

EventEase AI is an AI-powered event management assistant designed to help individuals and organizations plan and manage events efficiently.

It supports birthday parties, weddings, college events, farewells and corporate events.

It helps users collect event requirements, estimate budgets, check existing booking records, explore event services and receive general event-planning guidance.

On Day 6 of the **Drive Ready – AI Agents | One Person Company (OPC) Initiative**, I implemented a LangGraph-based workflow to connect different AI agents and test their responses to real-world event management queries.

## 🎯 Objective

- Build a structured workflow using LangGraph.
- Classify incoming event-related queries.
- Route messages to the appropriate AI agent.
- Handle event planning, service pricing and booking enquiries.
- Handle greetings and unrelated queries.
- Test and verify agent responses.

## 🛠️ Technologies Used

- Python
- LangChain
- LangGraph
- Groq LLM
- Google Colab
- Google Sheets
- ChromaDB
- Pydantic

## ⚙️ Implementation

### 1. LangGraph Workflow

Implemented a workflow that classifies incoming messages and routes them to the appropriate processing node.

The workflow includes:

- **Classify Node:** Identifies whether the user needs booking assistance, event-related information or a general response.
- **Event FAQ Node:** Handles general event planning questions using the FAQ agent.
- **Booking Node:** Collects event requirements, checks existing booking records and estimates event budgets.
- **Other Node:** Responds to greetings and unrelated questions.

### 2. Agent Integration

Integrated the following agents into the workflow:

- **FAQ Agent:** Provides general event management guidance using the ChromaDB knowledge base and relevant tools.
- **Booking Agent:** Helps collect customer details, event type, guest count, event date, location, required services and budget. It uses Google Sheets to retrieve service prices and calculate estimates.

### 3. Agent Testing

Created a collection of test messages to evaluate the workflow.

Example test queries:

- What is the catering price?
- I want to organize a birthday party for 100 guests.
- Good morning!
- How should I plan a college farewell?
- I want to arrange a wedding for 200 guests.
- What services are available for a corporate event?
- Calculate the budget for catering, decoration and photography.
- How can I organize an event within a limited budget?

Used `graph.stream()` with `stream_mode="updates"` to observe the execution steps and outputs of the workflow.

## 🔄 Workflow

1. Customer enters a message.
2. LangGraph receives the message.
3. The classification node identifies the intent.
4. The workflow routes the message to the appropriate agent.
5. The agent uses relevant tools or the knowledge base when required.
6. The response is generated and displayed to the customer.

## 💡 Key Learnings

- Understanding LangGraph workflows and nodes.
- Implementing conditional routing.
- Integrating multiple specialized AI agents.
- Connecting agents
