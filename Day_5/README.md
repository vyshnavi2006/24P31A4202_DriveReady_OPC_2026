# Day 05 – Retrieval-Augmented Generation (RAG) | EventEase AI

> **Drive Ready – AI Agents | One Person Company (OPC) Initiative**  
> **Department of Technical Training (DoTT), Aditya University**

## 📌 Project Overview

**EventEase AI** is an AI-powered event management assistant designed to help event organizers and business owners manage their event planning activities more efficiently.

On Day 5 of the Drive Ready – AI Agents initiative, I implemented a basic **Retrieval-Augmented Generation (RAG)** system using ChromaDB and LangChain.

This implementation enables EventEase AI to retrieve relevant information from its knowledge base and answer questions related to birthday planning, wedding management, event budgeting, venue selection, vendor coordination, booking procedures, scheduling, and risk management.

## 🎯 Objectives

- Understand the concept and workflow of Retrieval-Augmented Generation (RAG).
- Create a knowledge base using ChromaDB.
- Store event management-related information as documents.
- Retrieve relevant information based on user queries.
- Integrate the retrieval function with a LangChain tool.
- Connect the knowledge retrieval tool with the EventEase AI agent.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Colab | Development environment |
| Groq API | Large Language Model access |
| LangChain | Agent and tool integration |
| ChromaDB | Vector database for storing and retrieving information |
| Pydantic | Data validation |

## 🧠 Key Concepts Implemented

### 1. Retrieval-Augmented Generation (RAG)

RAG combines information retrieval with a Large Language Model (LLM).

Instead of relying only on the model's existing knowledge, the system first retrieves relevant information from a knowledge base and then uses that information to generate an answer.

**RAG Workflow:**

1. User asks a question.
2. The system searches the ChromaDB knowledge base.
3. Relevant documents are retrieved.
4. The retrieved information is provided to the AI agent.
5. The agent generates a response using the available information.

### 2. Creating a Knowledge Base

Created a collection of event management-related information for EventEase AI.

The knowledge base includes:

- Birthday party planning
- Wedding planning
- College events and farewell parties
- Event budget estimation
- Venue selection
- Decoration and catering
- Photography and videography
- Vendor selection
- Booking procedures
- Owner approval
- Event checklists
- Scheduling and time management
- Payment and cancellation policies
- Profit analysis
- Customer management
- Event risk management

### 3. ChromaDB Integration

Used ChromaDB to store and retrieve event management knowledge.

The implementation includes:

- Creating a ChromaDB client.
- Creating
