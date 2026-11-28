# Day 04 – Tools, Structured Output and Google Sheets

> **Drive Ready – AI Agents | One Person Company (OPC) Initiative**  
> **Department of Technical Training, Aditya University**  
> *Hands-on Curriculum: Building Production-Grade AI Agents and LLM Applications*

---

## 📌 Overview

Day 04 focuses on making AI agents more practical by connecting them with external tools, validating structured information, and storing business data in Google Sheets.

In this session, the **Sweet Crumbs Home Bakery Assistant** was developed further. Unlike a basic chatbot that only generates text, the assistant can now use Python functions to check product prices, verify opening hours, and save customer orders.

The implementation combines **LangChain tools, function calling, Pydantic validation, and Google Sheets integration** to create an AI-powered order management assistant.

## 🎯 Objectives

- Understand why AI agents need external tools.
- Learn how function calling works in LangChain.
- Create reusable Python tools using the `@tool` decorator.
- Build an AI agent using `create_agent`.
- Understand API rate limits and error handling.
- Extract and validate structured information using Pydantic.
- Connect Google Colab with Google Sheets.
- Automatically save customer orders using a custom tool.

## 🛠️ Technologies Used

- Python
- Google Colab
- LangChain
- Groq API
- Llama-compatible chat model (`openai/gpt-oss-20b`)
- Pydantic
- Google Sheets API
- gspread
- Google Authentication

## 📚 Tasks & Implementation

### Task 1: Understanding Why Agents Need Tools

Explored why an LLM alone is not sufficient for real-world business applications.

Identified situations where external tools are required:

- Checking current product prices.
- Verifying business opening hours.
- Performing accurate mathematical calculations.
- Saving customer orders.
- Accessing external business information.

**Key Learning:** Tools allow AI agents to access external information and perform actions instead of only generating text.

### Task 2: Understanding Function Calling

Learned how an AI model communicates with external Python functions through function calling.

The process involves:

1. The user sends a question.
2. The model identifies the required tool.
3. The model generates a tool call with arguments.
4. The Python application executes the function.
5. The tool result is returned to the model.
6. The model generates the final response.

**Key Learning:** The model decides which tool to use, but the actual function execution is handled by Python code.

### Task 3: Creating Tools Using the `@tool` Decorator

Created reusable tools using LangChain's `@tool` decorator.

Implemented the following tools:

- `get_price()` – Calculates the total price of bakery products based on quantity.
- `is_open()` – Checks the bakery's opening hours.
- `log_order()` – Validates and saves customer orders.

Focused on writing meaningful tool names, type hints, and clear docstrings so that the AI agent can select the correct tool.

**Key Learning:** Well-defined tool descriptions improve tool selection and make agents more reliable.

### Task 4: Building an AI Agent with Tools

Integrated the created tools with LangChain's `create_agent`.

The assistant can:

- Answer customer questions.
- Check product prices using `get_price`.
- Verify opening hours using `is_open`.
- Collect order details.
- Save complete customer orders using `log_order`.

Also explored agent execution traces using `pretty_print()` to understand the sequence of messages, tool calls, and tool responses.

### Task 5: Understanding API Rate Limits and Error Handling

Explored API rate limits and common errors such as **429 – Too Many Requests**.

Learned how to handle errors using:

- Retry mechanisms.
- `max_retries` configuration.
- Python `try-except` blocks.
- Proper error messages.
- Controlled API requests during testing.

**Key Learning:** Error handling helps maintain reliable agent execution when API requests fail or limits are reached.

### Task 6: Structured Output and Pydantic Validation

Used Pydantic to convert customer messages into structured and validated order information.

Created an `Order` model with the following fields:

- `name` – Customer name.
- `item` – Bakery product.
- `qty` – Required quantity.
- `date` – Pickup date.
- `eggless` – Eggless preference.

Applied validation rules to ensure that:

- Required fields contain valid information.
- Product names belong to the available menu.
- Quantity is an integer greater than or equal to 1.
- Boolean values are correctly validated.

Also explored LangChain's `with_structured_output()` method.

**Key Learning:** Pydantic ensures that customer information follows the required structure before it is processed or saved.

### Task 7: Integrating Google Sheets

Connected Google Colab with Google Sheets using `gspread` and Google authentication.

Implemented operations to:

- Authenticate the Google account.
- Create or access a Google Spreadsheet.
- Select the required worksheet.
- Add column headers.
- Insert customer order details using `append_row()`.

Each customer order is stored as a separate row in the Google Sheet.

**Key Learning:** Google Sheets can act as a simple business data storage system for managing customer orders.

### Task 8: Complete Integration – Chat to Google Sheets

Combined all the previous concepts into a single AI-powered bakery order management assistant.

The complete workflow:

1. Customer sends an order message.
2. AI agent understands the request.
3. Required details are collected.
4. Product prices are checked using tools.
5. Order information is validated using Pydantic.
6. The `log_order()` tool calculates the total and saves the order.
7. The assistant provides an order confirmation.

Tested incomplete and invalid inputs, including:

- Requesting a product that is not available.
- Placing an order without a pickup date.
- Entering an invalid quantity such as zero.

These tests help ensure that incomplete or invalid orders are not incorrectly saved.

## ⭐ Key Features

- AI-powered customer interaction.
- Automatic product price calculation.
- Opening-hours verification.
- Tool-based function execution.
- Structured customer order extraction.
- Pydantic data validation.
- Google Sheets integration.
- Automatic order logging.
- Error handling and retry mechanisms.
- Conversation history and agent execution tracing.

## 💡 Key Learnings

- Understood the importance of tools in AI agent development.
- Learned how function calling connects LLMs with Python functions.
- Implemented custom tools using LangChain's `@tool`.
- Built an AI agent using `create_agent`.
- Understood API rate limits and error handling.
- Learned structured data extraction using Pydantic.
- Integrated Google Sheets with Google Colab.
- Implemented automatic customer order storage.
- Understood how multiple components work together in a practical AI application.

## 🚀 Future Enhancements

- Add customer order tracking.
- Integrate inventory and stock management.
- Implement payment status tracking.
- Add automated order notifications.
- Build a customer order dashboard.
- Add owner approval before confirming orders.
- Support multiple bakery products and categories.
- Integrate additional business management tools.

## 📂 Project Structure

```text
Day-4/
│
├── README.md
├── Day4_Task.ipynb
└── tests.csv
```

*Update the filenames in this structure to match the files actually present in your repository.*

## ▶️ How to Run

### Option 1: Google Colab

1. Open the Day 04 notebook in Google Colab.
2. Install the required libraries:

   ```python
   !pip install -q langchain langchain-groq gspread
   ```

3. Add your `GROQ_API_KEY` to Google Colab Secrets.
4. Configure the Groq model.
5. Authenticate your Google account.
6. Connect to Google Sheets using `gspread`.
7. Execute the tool definitions and create the AI agent.
8. Test customer queries and verify the saved orders in Google Sheets.

### Option 2: Local Environment

1. Install Python and the required libraries.
2. Configure the required API credentials.
3. Set up Google Sheets authentication.
4. Execute the Python implementation.
5. Test the assistant and verify the order records.

## 🏁 Conclusion

Day 04 provided practical experience in developing AI agents that can interact with external tools and perform real-world business operations.

By combining LangChain tools, function calling, Pydantic validation, and Google Sheets integration, the Sweet Crumbs Home Bakery Assistant evolved from a simple conversational chatbot into a tool-enabled order management assistant.

This session established an important foundation for building more capable AI agents that can retrieve information, validate data, execute actions, and automate business workflows.

---

**Drive Ready – AI Agents | One Person Company (OPC) Initiative**  
**Department of Technical Training, Aditya University**
