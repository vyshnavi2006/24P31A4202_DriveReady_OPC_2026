# Day 04 – AI Agent Tools, Structured Output & Google Sheets Integration | EventEase AI

> **Drive Ready – AI Agents | One Person Company (OPC) Initiative**  
> **Department of Technical Training (DoTT), Aditya University**

## 📌 Project Overview

**EventEase AI** is an AI-powered Smart Event Management Assistant designed to help event organizers and business owners manage event planning activities efficiently.

On Day 4, I implemented tool-using AI agents using LangChain, structured data validation using Pydantic, and Google Sheets integration for storing and retrieving business information.

Unlike a basic chatbot, EventEase AI uses Python tools to retrieve event-related information, calculate budgets, check date availability, validate booking details, and record customer booking requests.

## 🎯 Objectives

- Understand how AI agents use tools to perform business operations.
- Create custom Python tools using LangChain's `@tool` decorator.
- Implement structured output and data validation using Pydantic.
- Integrate Google Sheets with Python using `gspread`.
- Retrieve service prices and existing booking information.
- Build an AI agent using LangChain's `create_agent()`.
- Implement conversation memory using LangGraph's `InMemorySaver`.
- Develop an event booking request management workflow.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Colab | Development environment |
| LangChain | AI agent and tool integration |
| LangChain Groq | Language model integration |
| Groq API | LLM access |
| GPT-OSS-20B | Language model |
| Pydantic | Structured data validation |
| Google Sheets | Business data storage |
| gspread | Google Sheets integration |
| LangGraph | Conversation memory |
| ChromaDB | Knowledge retrieval |

## 🧠 Key Concepts Implemented

### 1. Understanding AI Agent Tools

Introduced LangChain tools and understood how an AI agent can use Python functions to perform specific business operations.

In EventEase AI, tools are used for:

- Checking event service prices.
- Checking existing event date bookings.
- Calculating event budgets.
- Retrieving event management knowledge.
- Recording customer booking requests.

**Key Learning:** Tools allow an AI agent to interact with external data and perform operations instead of relying only on information provided in its system prompt.

### 2. Creating Custom Tools Using LangChain

Created custom Python functions using the `@tool` decorator.

The following tools were developed:

**1. `get_price()`**

Retrieves the price of an event service from Google Sheets and calculates the total price based on the requested quantity.

**2. `check_availability()`**

Checks existing booking records in Google Sheets to identify whether an event date already has a confirmed booking.

**3. `calculate_budget()`**

Calculates the estimated event budget based on selected services and guest count.

**4. `save_booking()`**

Validates and records a customer booking request in a separate Google Sheets worksheet after explicit customer approval.

**5. `search_faq()`**

Retrieves relevant event management information from the ChromaDB knowledge base using semantic search.

**Key Learnings:**

- The `@tool` decorator converts Python functions into LangChain tools.
- Function names and descriptions help the agent understand when to use each tool.
- Type hints and docstrings make tool usage clearer.
- Python functions perform the actual operations when invoked by the agent.

### 3. Structured Output and Data Validation Using Pydantic

Used Pydantic to define and validate structured event booking data.

Created an `EventBooking` model with the following fields:

| Field | Description |
|---|---|
| customer_name | Name of the customer |
| event_type | Type of event being organized |
| guest_count | Number of expected guests |
| event_date | Scheduled event date |
| location | Event venue or location |
| services | List of required event services |
| budget | Customer's estimated budget |

**Validation Rules:**

- `guest_count` must be at least 1 using `ge=1`.
- `budget` must be greater than 0 using `gt=0`.

**Key Learning:** Pydantic helps maintain structured and valid business records before storing customer information.

### 4. Google Sheets Integration Using gspread

Integrated Google Sheets with Python using the `gspread` library to store and retrieve event management information.

Created a spreadsheet named:

**EventEase Customer Bookings**

It contains two separate worksheets:

**Service Prices**

| Column | Purpose |
|---|---|
| service_name | Name of the event service |
| unit_price | Price of the service |

Example services include catering, decoration, photography, and sound systems.

**Customer Bookings**

Stores the following information:

- Customer name
- Event type
- Guest count
- Event date
- Location
- Required services
- Budget
- Booking status

**Important Operations:**

- `gc.create()` – Creates a new Google spreadsheet.
- `gc.open()` – Opens an existing spreadsheet.
- `sh.sheet1` – Accesses the first worksheet.
- `ws.get_all_records()` – Retrieves service price records.
- `ws.append_row()` – Adds a new booking record.

**Key Learning:** Google Sheets can act as a simple business data storage system for a prototype. Python can retrieve and update records using `gspread`.

### 5. Creating the EventEase AI Agent with Tools

Created a tool-using AI agent using LangChain's `create_agent()` function.

Connected the following tools to the agent:

- `get_price`
- `check_availability`
- `calculate_budget`
- `save_booking`
- `search_faq`

**Agent Responsibilities:**

- Understand customer and event organizer questions.
- Select the appropriate tool based on the request.
- Retrieve event service prices from Google Sheets.
- Check existing event booking records.
- Calculate estimated event budgets.
- Retrieve event management guidance from ChromaDB.
- Help manage customer booking requests.
- Communicate results in simple language.

**Key Learning:** The agent can decide which registered tool to call based on the user's request. The tool executes the Python operation, and its result is returned to the agent to prepare a response.

### 6. Conversation Memory and Agent Interaction

Implemented conversation memory using LangGraph's `InMemorySaver` checkpointer.

This maintains separate conversations using thread IDs.

**Key Learnings:**

- The `chat()` function accepts a thread ID and user message.
- `agent.invoke()` executes the agent.
- The checkpointer maintains conversation state between interactions.
- Different thread IDs maintain separate conversations.
- The latest message contains the agent's final response.
- Error handling provides a user-friendly response when execution fails.

### 7. Event Booking Request Management

Created an event booking workflow to help event organizers collect customer requirements and record booking requests.

**Workflow:**

1. The customer enquires about organizing an event.
2. EventEase AI collects the customer name, event type, guest count, event date, location, required services, and budget.
3. The agent checks existing booking records and retrieves relevant service prices.
4. The agent calculates the estimated event budget.
5. The booking details are presented to the customer for approval.
6. The customer explicitly approves the booking request.
7. The `save_booking()` tool validates the details using Pydantic.
8. The request is recorded in the Google Sheets Customer Bookings worksheet with Pending status.
9. The business owner reviews and confirms the booking.

**Example Interaction:**

**Customer:** I want to organize a birthday party for 50 guests on 20 December 2026 at Rajahmundry.

**EventEase AI:** Sure! I can help you plan your birthday party. Would you like to include catering, decoration, photography, or other services?

**Customer:** I need catering and decoration within ₹30,000.

**EventEase AI:** I have prepared your estimated event budget. Would you like me to record this booking request?

**Customer:** Yes, I approve.

**EventEase AI:** Records the request as Pending in Google Sheets.

**Key Learning:** Customer approval is required before recording a booking request. The business owner must confirm the booking before it is treated as confirmed.

## ⚙️ Implementation Workflow

```text
                 Customer Query
                       |
                       v
                EventEase AI Agent
                       |
                       v
                Select Appropriate Tool
                       |
          +------------+------------+
          |            |            |
          v            v            v
       Pricing     Availability   Budget
        Tool          Tool       Calculation
          |            |            |
          +------------+------------+
                       |
                       v
                Google Sheets
                       |
                       v
                 ChromaDB FAQ
                       |
                       v
                Booking Validation
                   (Pydantic)
                       |
                       v
                Customer Approval
                       |
                       v
                Save Booking Request
                       |
                       v
                 Google Sheets
```

## 🧪 Sample Queries

The following queries can be used to test EventEase AI:

1. What is the price of catering?
2. Is my event date available?
3. Calculate the budget for catering and decoration for 50 guests.
4. How do I submit an event booking request?
5. How can I prevent delays during an event?
6. What should I consider when selecting a wedding venue?
7. How should I prepare an event checklist?
8. Can you help me organize a birthday party?
9. What services are available for a college farewell?
10. Can you record my event booking request?

## 📚 Key Learnings

- Learned how to convert Python functions into tools using LangChain's `@tool` decorator.
- Understood how an LLM selects tools and how Python executes the requested operations.
- Implemented structured event booking data validation using Pydantic.
- Integrated Google Sheets with Python using `gspread`.
- Retrieved service prices and stored customer booking records.
- Created an AI agent with multiple tools using `create_agent()`.
- Implemented separate conversations using thread-based checkpointing.
- Added exception handling for unexpected agent errors.
- Understood how AI agents can support event planning and booking operations.

## 🚀 Future Enhancements

- Integrate a permanent database for managing multiple events and customers.
- Add PDF and Excel uploads for event quotations and service packages.
- Implement advanced event budget estimation and expense tracking.
- Integrate real-time venue and vendor availability.
- Compare vendors based on price, availability, service quality, and delivery time.
- Add owner-approved booking and payment workflows.
- Generate event quotations and invoices automatically.
- Integrate Google Calendar for event scheduling and reminders.
- Develop a user-friendly event management dashboard.
- Support multiple event organizers and customer accounts.

## 👨‍💻 Project Information

| Detail | Information |
|---|---|
| Project Name | EventEase AI – Smart Event Management Assistant |
| Program | Drive Ready – AI Agents \| One Person Company (OPC) Initiative |
| Department | Department of Technical Training (DoTT) |
| Institution | Aditya University |
| Day | 04 |
| Topic | AI Agent Tools, Structured Output & Google Sheets Integration |

## ✅ Conclusion

Day 4 helped develop a practical understanding of LangChain tools, function calling, structured data validation, conversation memory, and Google Sheets integration.

By applying these concepts to **EventEase AI – Smart Event Management Assistant**, the project moves beyond a basic chatbot towards a tool-using AI assistant capable of retrieving event service information, calculating budgets, managing customer booking requests, and supporting event planning activities.

This implementation establishes a foundation for building a smarter and more efficient event management platform.
