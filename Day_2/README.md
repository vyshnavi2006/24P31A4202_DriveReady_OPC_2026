Day 2: Advanced Prompting, Few-Shot Classification, Structured JSON & Memory State

Drive Ready – AI Agents | One Person Company (OPC) Initiative

Department of Technical Training, Aditya University

Overview

Day 2 focuses on advanced prompt engineering, few-shot in-context learning for intent classification, structured JSON data extraction, and conversational memory management.

The tasks are implemented using EventEase AI – Smart Event Management Assistant, an AI-powered assistant designed to help event organizers plan events, manage budgets, coordinate with vendors, handle customer enquiries, and organize bookings efficiently.

Tasks Covered

Task 1: Prompt Anatomy & Negative Constraint Enforcement

Implementation:

Developed a customized system prompt for EventEase AI with event management-specific instructions, responsibilities, and safety rules.

Test Input:

"Can your decorator arrange the birthday decorations by tomorrow?"

Logic & Behavior:

Without Strict Rules:
The assistant may provide a general answer and promise that the decorator can complete the arrangements by tomorrow without verifying actual availability.

With Explicit Negative Rules:
The assistant avoids promising unverified delivery or service arrangements and informs the customer when vendor information is unavailable.

Key Rules:

- Never invent event details, vendor prices, or availability.
- Never guarantee event arrangements without verified information.
- Never confirm bookings without event owner approval.
- Never make payments without authorization.
- Never provide incorrect budget estimates as confirmed prices.

Task 2: Few-Shot In-Context Intent Classification

Implementation:

Used few-shot prompting with three example message pairs to classify event management queries into three categories: planning, vendor, or budget.

Few-Shot Exemplars:

"I want to organize a birthday party for 50 people." → planning

"Which decorator provides affordable birthday decorations?" → vendor

"My total event budget is ₹30,000. Help me divide the expenses." → budget

Test Messages:

"Help me organize a college farewell party." → planning

"Can you suggest photographers for my birthday party?" → vendor

"How can I manage my event expenses?" → budget

"Create a schedule for a college cultural fest." → planning

"Which caterer provides affordable food services?" → vendor

Outcome:

Explored how few-shot prompting helps an LLM identify and categorize different event management queries without training a separate classification model.

Task 3: Structured JSON Extraction & Sanitization

Implementation:

Developed a structured information extraction prompt that converts customer event requirements into valid JSON.

Required JSON Keys:

- customer_name – Name of the customer.
- event_type – Type of event.
- event_date – Date of the event.
- location – Event location.
- guest_count – Expected number of guests.
- budget – Total event budget.
- services – Required event services.

Input Query:

"My name is Rahul. I want to organize a birthday party on 30 November 2026 at Kakinada for 50 guests. My budget is ₹30,000. I need decoration, catering and photography."

Parsing Logic:

import json

cleaned = reply.removeprefix("```json").removeprefix("```").removesuffix("```").strip()

event = json.loads(cleaned)

print(event["event_type"], event["guest_count"])

Expected Parsed Output:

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

Task 4: Conversational Memory & State Management

Implementation:

Explored conversational memory to help EventEase AI remember customer details and event requirements across multiple messages.

Example Conversation:

Customer: "I want to organize a birthday party for 50 people."

AI: "Sure! What is your preferred budget?"

Customer: "My budget is ₹30,000."

AI: "Great! I will consider a budget of ₹30,000 for your birthday party for 50 guests."

Customer: "Suggest suitable decorations."

AI: "For your birthday party, I recommend balloon decorations, a themed backdrop and a photo booth."

Outcome:

Explored how conversational memory helps an AI assistant maintain context, remember customer preferences, and provide personalized event planning suggestions.
