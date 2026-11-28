# Day 03 – LangChain Expression Language (LCEL), Automated Evaluation & Agent Architectures

## 📌 Overview

This task is part of the **Drive Ready – AI Agents | One Person Company (OPC) Initiative** conducted by the **Department of Technical Training, Aditya University**.

Day 03 focuses on building and improving LLM applications using LangChain Expression Language (LCEL), implementing automated testing and evaluation frameworks, comparing prompt versions, understanding temperature sensitivity, and identifying when to use an AI Agent instead of traditional Python code or a single LLM call.

The concepts are implemented using **EventEase AI – Smart Event Management Assistant**, an AI-powered assistant designed to help event organizers plan birthday parties, manage college events, coordinate with vendors, estimate budgets, and handle customer bookings efficiently.

## 🎯 Objective

To develop a better understanding of LangChain Expression Language, conversational chains, automated response evaluation, prompt engineering, temperature settings, and AI Agent architectures by implementing them in EventEase AI.

## 🛠️ Technologies Used

- Python
- Google Colab
- Groq API
- LangChain
- LangChain Expression Language (LCEL)
- LangChain Core
- LangChain Groq
- Llama 3.3 70B Versatile
- CSV
- JSON
- Pandas

## ⚙️ Tasks Covered

### Task 1: Conversational Chains with LCEL

**Implementation:**

- Created a conversational AI chain using LangChain Expression Language (LCEL).
- Used `ChatPromptTemplate` to define the system and human messages.
- Implemented `MessagesPlaceholder` to maintain conversation history.
- Integrated the LLM with the prompt using the LCEL pipe operator (`|`).
- Used `StrOutputParser` to generate simple text responses.
- Tested conversational memory using multiple interactions.

**Key Learning:**

Learned how to build conversational AI applications using LCEL and maintain context across multiple interactions.

### Task 2: Automated Testing & Evaluation Framework

**Implementation:**

- Developed a custom testing function called `run_tests`.
- Created a CSV-based test dataset containing event management questions.
- Sent each test question to the LCEL chain.
- Checked whether the expected keyword appeared in the AI response.
- Displayed PASS or FAIL for each test case.
- Calculated the overall test pass percentage.

**Benchmark Test Cases:**

| Test Question | Expected Keyword |
|---|---|
| How can I organize a birthday party? | birthday |
| Help me plan a college farewell. | college |
| How can I manage my event budget? | budget |
| How can I find suitable event vendors? | vendors |
| Suggest decorations for a birthday party. | decorations |
| How can I manage customer bookings? | bookings |
| Can you prepare an event schedule? | schedule |

**Key Learning:**

Understood how automated testing helps evaluate AI-generated responses and measure application performance using predefined test cases.

### Task 3: Prompt Engineering Iteration & Comparative Evaluation

**Implementation:**

Improved the EventEase AI system prompt through three different versions.

- **SYSTEM_V1:** Basic role definition for an event management assistant.
- **SYSTEM_V2:** Added specific instructions for event planning, budget estimation, vendor selection, and booking management.
- **SYSTEM_V3:** Added stronger restrictions against inventing vendor prices, availability, event details, and booking confirmations.

**Key Learning:**

Learned how prompt engineering improves the clarity, reliability, and relevance of AI responses. Comparing different prompt versions helps identify effective instructions.

### Task 4: Temperature Sensitivity & Stability Testing

**Implementation:**

- Tested different temperature settings for the Groq LLM.
- Compared AI responses using low and higher temperature values.
- Observed changes in response wording and creativity.
- Evaluated how temperature affects keyword-based test results.

**Key Observations:**

- Low temperature generally produces more consistent responses.
- Higher temperature can produce more variation and creative suggestions.
- Keyword-based tests may fail when the model uses synonyms instead of expected keywords.
- Temperature does not guarantee factual accuracy.

**Key Learning:**

Understood how temperature settings influence LLM response generation and why lower temperature values are useful for repeatable automated testing.

### Task 5: Architectural Decision Framework – Agent or Not?

Explored when to use traditional Python code, a single LLM call, or an autonomous AI Agent for different event management operations.

**1. Plain Python Code – Deterministic Operations**

Examples:

- Calculating the total cost of event services.
- Calculating catering expenses based on guest count.
- Checking whether the event budget is sufficient.
- Calculating the remaining budget.
- Maintaining customer and booking records.

**2. Single LLM Call – Language Understanding & Generation**

Examples:

- Explaining how to organize a birthday party.
- Suggesting creative event themes.
- Providing ideas to reduce event expenses.
- Generating a simple event schedule.
- Explaining different decoration options.

**3. AI Agent – Multi-Step & Goal-Oriented Tasks**

Example:

Planning a birthday party for 100 guests, checking the available budget, identifying suitable decorators and caterers, comparing prices, preparing an event plan, and generating a quotation for owner approval.

**Architectural Decision:**

EventEase AI combines three approaches:

- Python functions for calculations and booking operations.
- LLM for understanding customer requests and generating event plans.
- AI Agents for coordinating multi-step event planning and vendor workflows.

**Key Learning:**

Understood the differences between traditional programming, LLM applications, and AI Agents, and learned when each approach is appropriate.

## ✨ Key Learnings

- LangChain Expression Language (LCEL)
- Conversational Chains and Memory
- Automated Testing and Evaluation
- CSV-Based Test Frameworks
- Prompt Engineering and Version Comparison
- Temperature Sensitivity Testing
- Python-Based Deterministic Operations
- Single LLM Call vs AI Agent
- Multi-Step Agent Architectures

## 📂 Project Structure

```text
Day_03/
│
├── README.md
├── Day3_Task.ipynb
├── task.py
└── eventease_tests.csv
```

## 🚀 How to Run

### Option 1: Google Colab

1. Open the EventEase AI notebook in Google Colab.
2. Install the required libraries.
3. Configure the Groq API key securely using Colab Secrets.
4. Execute the LCEL conversational chain.
5. Create or load the CSV test dataset.
6. Execute the `run_tests()` function.
7. Compare different prompt versions and temperature settings.
8. Explore the AI Agent architecture.

### Option 2: Run Locally

1. Install Python and the required libraries.
2. Clone or download the project repository.
3. Configure the Groq API key securely.
4. Navigate to the Day_03 folder.
5. Execute the Python script.

```bash
cd Day_03
python task.py
```

## 🔮 Future Enhancements

- Connect real vendor information through a database.
- Enable customer event requirement submissions.
- Implement event budget tracking.
- Add automated booking reminders.
- Integrate vendor comparison tools.
- Generate quotations and invoices with owner approval.
- Build a multi-event management dashboard.
- Implement multiple specialized AI Agents using LangGraph.

## 🎓 Workshop Details

**Initiative:** Drive Ready – AI Agents | One Person Company (OPC)

**University:** Aditya University

**Department:** Department of Technical Training (DoTT)

**Duration:** 12 Days

---

## 📝 Conclusion

Day 03 strengthened the practical understanding of LangChain, LCEL, automated evaluation, prompt engineering, and AI Agent architectures.

These concepts provide a foundation for developing EventEase AI into an intelligent event management assistant that helps organizers plan celebrations, manage budgets, coordinate with vendors, and make better event management decisions.

*Day 03 – Building Conversational Chains, Evaluating LLM Applications and Understanding AI Agent Architectures.*
