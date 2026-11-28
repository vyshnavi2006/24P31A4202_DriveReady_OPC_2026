# Day 02 – Advanced Prompting, Few-Shot Classification, Structured JSON & Memory State

## 📌 Overview

This task is part of the **Drive Ready – AI Agents | One Person Company (OPC) Initiative** conducted by the **Department of Technical Training, Aditya University**.

Day 02 focuses on advanced prompt engineering, few-shot in-context learning for intent classification, structured JSON data extraction, and conversational memory management.

The tasks are implemented using **EventEase AI – Smart Event Management Assistant**, an AI-powered assistant designed to help event organizers plan events, manage budgets, coordinate with vendors, handle customer enquiries, and organize bookings efficiently.

## 🎯 Objective

To enhance EventEase AI by implementing advanced prompting techniques, classifying customer queries using few-shot learning, extracting event information into structured JSON format, and maintaining conversational context through memory state management.

## 🛠️ Technologies Used

- Python
- Google Colab
- Groq API
- LangChain
- Large Language Models (LLMs)
- JSON

## ⚙️ Tasks Covered

### Task 1: Prompt Anatomy & Negative Constraint Enforcement

**Implementation:**

- Developed a customized system prompt for EventEase AI.
- Added event management-specific instructions, responsibilities, and safety rules.
- Implemented negative constraints to prevent the AI from making false promises or providing unverified information.

**Key Rules:**

- Never invent event details, vendor prices, or availability.
- Never guarantee arrangements without verified information.
- Never confirm bookings without event owner approval.
- Never make payments without authorization.
- Never provide incorrect budget estimates as confirmed prices.

**Outcome:**

Understood how explicit instructions and negative constraints improve AI response reliability and prevent misleading information.

### Task 2: Few-Shot In-Context Intent Classification

**Implementation:**

- Used few-shot prompting with three example message pairs.
- Classified event management queries into three categories:
  - Planning
  - Vendor
  - Budget
- Tested the classification system with different customer queries.

**Example Classifications:**

| Customer Query | Category |
|---|---|
| Help me organize a college farewell party. | Planning |
| Can you suggest photographers for my birthday party? | Vendor |
| How can I manage my event expenses? | Budget |
| Create a schedule for a college cultural fest. | Planning |
| Which caterer provides affordable food services? | Vendor |

**Outcome:**

Explored how few-shot prompting enables an LLM to identify and categorize customer queries without training a separate classification model.

### Task 3: Structured JSON Extraction & Sanitization

**Implementation:**

- Developed a structured information extraction prompt.
- Converted customer event requirements into valid JSON format.
- Used Python's `json` module to clean and parse the AI-generated response.
- Extracted individual event details from the structured data.

**Required JSON Fields:**

- `customer_name`
- `event_type`
- `event_date`
- `location`
- `guest_count`
- `budget`
- `services`

**Sample Input:**

"My name is Rahul. I want to organize a birthday party on 30 November 2026 at Kakinada for 50 guests. My budget is ₹30,000. I need decoration, catering and photography."

**Expected Output:**

```json
{
    "customer_name": "Rahul",
    "event_type": "birthday party",
    "event_date": "30 November 2026",
    "location": "Kakinada",
    "guest_count": 50,
    "budget": 30000,
    "services": [
        "decoration",
        "catering",
        "photography"
    ]
}
```

**Outcome:**

Learned how to extract unstructured customer messages into structured JSON data for further processing and event management operations.

### Task 4: Conversational Memory & State Management

**Implementation:**

- Explored conversational memory and state management.
- Enabled EventEase AI to maintain context across multiple messages.
- Remembered customer preferences and event requirements.
- Generated personalized suggestions based on previously shared information.

**Sample Conversation:**

- Customer: "I want to organize a birthday party for 50 people."
- AI: "Sure! What is your preferred budget?"
- Customer: "My budget is ₹30,000."
- AI: "Great! I will consider a budget of ₹30,000 for your birthday party for 50 guests."
- Customer: "Suggest suitable decorations."
- AI: "For your birthday party, I recommend balloon decorations, a themed backdrop and a photo booth."

**Outcome:**

Understood how conversational memory helps AI assistants maintain context, remember customer preferences, and provide personalized event planning suggestions.

## ✨ Key Learnings

- Advanced Prompt Engineering
- Prompt Anatomy and Negative Constraints
- Few-Shot In-Context Learning
- Intent Classification
- Structured JSON Generation
- JSON Parsing and Sanitization
- Conversational Memory
- State Management in AI Agents

## 📂 Project Structure

```text
Day_02/
│
├── README.md
├── Day2_Task.ipynb
└── Day2_Task_practice.ipynb
```

## 🚀 How to Run

1. Open the required `.ipynb` notebook in Google Colab.
2. Configure the Groq API key securely using Colab Secrets.
3. Install the required dependencies.
4. Execute the notebook cells sequentially.
5. Test EventEase AI using different event management queries.
6. Observe intent classification, JSON extraction, and conversational memory responses.

## 🎓 Workshop Details

**Initiative:** Drive Ready – AI Agents | One Person Company (OPC)

**University:** Aditya University

**Department:** Department of Technical Training (DoTT)

**Duration:** 12 Days

---

*Day 02 – Exploring Advanced Prompting, Few-Shot Learning, Structured Data Extraction and Conversational Memory.*
