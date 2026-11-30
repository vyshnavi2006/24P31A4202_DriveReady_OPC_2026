{
  "nbformat": 4,
  "nbformat_minor": 0,
  "metadata": {
    "colab": {
      "provenance": [],
      "authorship_tag": "ABX9TyOCe2gZhz+t+O9MSOIF5By8",
      "include_colab_link": true
    },
    "kernelspec": {
      "name": "python3",
      "display_name": "Python 3"
    },
    "language_info": {
      "name": "python"
    }
  },
  "cells": [
    {
      "cell_type": "markdown",
      "metadata": {
        "id": "view-in-github",
        "colab_type": "text"
      },
      "source": [
        "<a href=\"https://colab.research.google.com/github/vyshnavi2006/24P31A4202_DriveReady_OPC_2026/blob/main/Day_6/task_6.py\" target=\"_parent\"><img src=\"https://colab.research.google.com/assets/colab-badge.svg\" alt=\"Open In Colab\"/></a>"
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "!pip install -q chromadb langchain langchain-groq langgraph pydantic"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "XOnm7BCIsxgt",
        "outputId": "b3e6bc58-2c74-4e3c-a658-4a45e4b7d02e"
      },
      "execution_count": 1,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "\u001b[31mERROR: pip's dependency resolver does not currently take into account all the packages that are installed. This behaviour is the source of the following dependency conflicts.\n",
            "google-adk 2.7.1 requires opentelemetry-api<=1.42.1,>=1.39, but you have opentelemetry-api 1.45.2 which is incompatible.\n",
            "google-adk 2.7.1 requires opentelemetry-sdk<=1.42.1,>=1.39, but you have opentelemetry-sdk 1.45.2 which is incompatible.\n",
            "tweepy 4.17.0 requires oauthlib<4,>=3.2.0, but you have oauthlib 4.0.1 which is incompatible.\u001b[0m\u001b[31m\n",
            "\u001b[0m"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "from typing import Literal\n",
        "from typing_extensions import TypedDict\n",
        "from pydantic import BaseModel, Field\n",
        "from langgraph.graph import StateGraph, START, END\n",
        "\n",
        "class EventEaseState(TypedDict):\n",
        "    message: str\n",
        "    intent: str\n",
        "    reply: str\n",
        "\n",
        "class Intent(BaseModel):\n",
        "    intent: Literal[\"booking\", \"event_faq\", \"other\"] = Field(\n",
        "        description=(\n",
        "            \"booking = wants to organize an event, request a booking, \"\n",
        "            \"or provide event requirements for birthdays, weddings, \"\n",
        "            \"college events or corporate events; \"\n",
        "\n",
        "            \"event_faq = asks about service prices, event planning, \"\n",
        "            \"catering, decoration, photography, budgets or policies; \"\n",
        "\n",
        "            \"other = greetings or unrelated questions\"\n",
        "        )\n",
        "    )\n",
        "\n",
        "classifier = llm.with_structured_output(Intent)\n",
        "\n",
        "print(\"EventEase AI state and classifier created!\")"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "cPkZmrcrtLo8",
        "outputId": "60f77967-e669-4bfb-9126-58bd2e2fddb4"
      },
      "execution_count": 11,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "EventEase AI state and classifier created!\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "from langchain.tools import tool\n",
        "from datetime import datetime\n",
        "\n",
        "@tool\n",
        "def search_faq(query: str) -> str:\n",
        "    \"\"\"Search general event management FAQs.\"\"\"\n",
        "    results = faq.query(\n",
        "        query_texts=[query],\n",
        "        n_results=3\n",
        "    )\n",
        "    docs = results.get(\"documents\", [[]])[0]\n",
        "    return \"\\n\".join(docs) if docs else \"No matching FAQ found.\"\n",
        "\n",
        "\n",
        "@tool\n",
        "def get_price(item: str) -> str:\n",
        "    \"\"\"Get actual event service prices from Google Sheets.\"\"\"\n",
        "    records = ws.get_all_records()\n",
        "\n",
        "    for record in records:\n",
        "        name = str(record.get(\"service_name\", \"\"))\n",
        "\n",
        "        if name.lower() == item.lower():\n",
        "            return f\"{name}: Rs. {record.get('price')}\"\n",
        "\n",
        "    return f\"{item} not found in the service catalog.\"\n",
        "\n",
        "\n",
        "@tool\n",
        "def check_availability(event_date: str) -> str:\n",
        "    \"\"\"Check existing event booking records for a date.\"\"\"\n",
        "    records = booking_ws.get_all_records()\n",
        "\n",
        "    matching = [\n",
        "        record for record in records\n",
        "        if str(record.get(\"event_date\", \"\")).strip() == event_date.strip()\n",
        "    ]\n",
        "\n",
        "    if matching:\n",
        "        return f\"Existing booking records: {matching}\"\n",
        "\n",
        "    return (\n",
        "        \"No existing booking records found. \"\n",
        "        \"Real-world availability still requires owner verification.\"\n",
        "    )\n",
        "\n",
        "\n",
        "@tool\n",
        "def calculate_budget(services: str, guest_count: int) -> str:\n",
        "    \"\"\"Calculate an estimated event budget using Google Sheets prices.\"\"\"\n",
        "    records = ws.get_all_records()\n",
        "    total = 0\n",
        "    breakdown = []\n",
        "\n",
        "    for service in services.split(\",\"):\n",
        "        service = service.strip()\n",
        "        found = False\n",
        "\n",
        "        for record in records:\n",
        "            name = str(record.get(\"service_name\", \"\"))\n",
        "\n",
        "            if name.lower() == service.lower():\n",
        "                price = float(record.get(\"price\", 0))\n",
        "                category = str(record.get(\"category\", \"\")).lower()\n",
        "\n",
        "                quantity = guest_count if \"catering\" in category else 1\n",
        "                amount = price * quantity\n",
        "\n",
        "                total += amount\n",
        "                breakdown.append(\n",
        "                    f\"{name}: Rs. {amount}\"\n",
        "                )\n",
        "\n",
        "                found = True\n",
        "                break\n",
        "\n",
        "        if not found:\n",
        "            return f\"Price not found for {service}.\"\n",
        "\n",
        "    return \"\\n\".join(breakdown) + f\"\\nTotal: Rs. {total}\"\n",
        "\n",
        "\n",
        "print(\"All four EventEase tools recreated successfully!\")"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "1xIzTYsVwVTh",
        "outputId": "fb30f1b0-f8e9-429e-d4e7-76f70140ed2e"
      },
      "execution_count": 13,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "All four EventEase tools recreated successfully!\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "print(search_faq.name)\n",
        "print(get_price.name)\n",
        "print(check_availability.name)\n",
        "print(calculate_budget.name)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "sye1_KwOwYf-",
        "outputId": "7eb03a75-e9f5-4293-b9ba-4ecd79f1f1a0"
      },
      "execution_count": 14,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "search_faq\n",
            "get_price\n",
            "check_availability\n",
            "calculate_budget\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "faq_agent = create_agent(\n",
        "    model=llm,\n",
        "    tools=[\n",
        "        search_faq,\n",
        "        get_price,\n",
        "        check_availability,\n",
        "        calculate_budget\n",
        "    ],\n",
        "    system_prompt=FAQ_PROMPT\n",
        ")\n",
        "\n",
        "booking_agent = create_agent(\n",
        "    model=llm,\n",
        "    tools=[\n",
        "        get_price,\n",
        "        check_availability,\n",
        "        calculate_budget\n",
        "    ],\n",
        "    system_prompt=BOOKING_PROMPT\n",
        ")\n",
        "\n",
        "print(\"EventEase FAQ Agent created!\")\n",
        "print(\"EventEase Booking Agent created!\")"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "PL3KS5rbt90B",
        "outputId": "283544b6-80fc-4ee1-8d6d-a07043c66f31"
      },
      "execution_count": 15,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "EventEase FAQ Agent created!\n",
            "EventEase Booking Agent created!\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "\n",
        "import json\n",
        "from typing import Literal\n",
        "from pydantic import BaseModel, Field\n",
        "\n",
        "class Intent(BaseModel):\n",
        "    intent: Literal[\"booking\", \"event_faq\", \"other\"] = Field(\n",
        "        description=\"The category of the user's message\"\n",
        "    )\n",
        "\n",
        "classifier_llm = llm.bind(\n",
        "    response_format={\"type\": \"json_object\"}\n",
        ")\n",
        "\n",
        "def classify_intent(message: str) -> str:\n",
        "    response = classifier_llm.invoke([\n",
        "        (\n",
        "            \"system\",\n",
        "            \"\"\"\n",
        "            Classify the user's message into exactly one category.\n",
        "\n",
        "            booking:\n",
        "            User wants to organize an event, request a booking,\n",
        "            or provide requirements for birthdays, weddings,\n",
        "            college events or corporate events.\n",
        "\n",
        "            event_faq:\n",
        "            User asks about event planning, prices, catering,\n",
        "            decoration, photography, budgets or event policies.\n",
        "\n",
        "            other:\n",
        "            Greetings or unrelated questions.\n",
        "\n",
        "            Return only valid JSON:\n",
        "            {\"intent\": \"booking\"}\n",
        "            \"\"\"\n",
        "        ),\n",
        "        (\"human\", message)\n",
        "    ])\n",
        "\n",
        "    data = json.loads(response.content)\n",
        "    return Intent.model_validate(data).intent\n"
      ],
      "metadata": {
        "id": "gGwa0YCRw672"
      },
      "execution_count": 18,
      "outputs": []
    },
    {
      "cell_type": "code",
      "source": [
        "\n",
        "test_messages = [\n",
        "    \"What is the catering price?\",\n",
        "    \"I want to organize a birthday party for 100 guests.\",\n",
        "    \"Good morning!\",\n",
        "    \"How should I plan a college farewell?\",\n",
        "    \"I want to arrange a wedding with 200 guests.\"\n",
        "]\n",
        "\n",
        "for msg in test_messages:\n",
        "    print(msg, \"->\", classify_intent(msg))\n"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "L4zHS2rjxBUw",
        "outputId": "71563e80-987a-49c1-f8c2-bcba0d45ceda"
      },
      "execution_count": 19,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "What is the catering price? -> event_faq\n",
            "I want to organize a birthday party for 100 guests. -> booking\n",
            "Good morning! -> other\n",
            "How should I plan a college farewell? -> event_faq\n",
            "I want to arrange a wedding with 200 guests. -> booking\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "from langchain_core.messages import HumanMessage\n",
        "\n",
        "def classify(state: EventEaseState) -> dict:\n",
        "    result = classifier.invoke(state[\"message\"])\n",
        "    return {\"intent\": result.intent}\n",
        "\n",
        "\n",
        "def ask_agent(agent, message: str) -> str:\n",
        "    result = agent.invoke({\n",
        "        \"messages\": [\n",
        "            HumanMessage(content=message)\n",
        "        ]\n",
        "    })\n",
        "\n",
        "    return result[\"messages\"][-1].content\n",
        "\n",
        "\n",
        "def answer_faq(state: EventEaseState) -> dict:\n",
        "    return {\n",
        "        \"reply\": ask_agent(faq_agent, state[\"message\"])\n",
        "    }\n",
        "\n",
        "\n",
        "def take_booking(state: EventEaseState) -> dict:\n",
        "    return {\n",
        "        \"reply\": ask_agent(booking_agent, state[\"message\"])\n",
        "    }\n",
        "\n",
        "\n",
        "def other(state: EventEaseState) -> dict:\n",
        "    return {\n",
        "        \"reply\": (\n",
        "            \"Hello! Welcome to EventEase AI. \"\n",
        "            \"I can help you organize birthday parties, weddings, \"\n",
        "            \"college events and corporate events.\"\n",
        "        )\n",
        "    }\n",
        "\n",
        "\n",
        "def route(state: EventEaseState) -> str:\n",
        "    return state[\"intent\"]\n",
        "\n",
        "\n",
        "# Build LangGraph workflow\n",
        "builder = StateGraph(EventEaseState)\n",
        "\n",
        "builder.add_node(\"classify\", classify)\n",
        "builder.add_node(\"faq\", answer_faq)\n",
        "builder.add_node(\"booking\", take_booking)\n",
        "builder.add_node(\"other\", other)\n",
        "\n",
        "builder.add_edge(START, \"classify\")\n",
        "\n",
        "builder.add_conditional_edges(\n",
        "    \"classify\",\n",
        "    route,\n",
        "    {\n",
        "        \"booking\": \"booking\",\n",
        "        \"event_faq\": \"faq\",\n",
        "        \"other\": \"other\"\n",
        "    }\n",
        ")\n",
        "\n",
        "builder.add_edge(\"faq\", END)\n",
        "builder.add_edge(\"booking\", END)\n",
        "builder.add_edge(\"other\", END)\n",
        "\n",
        "graph = builder.compile()\n",
        "\n",
        "# Display workflow\n",
        "from IPython.display import Image, display\n",
        "\n",
        "display(Image(graph.get_graph().draw_mermaid_png()))\n",
        "\n",
        "print(\"EventEase LangGraph workflow compiled successfully!\")"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/",
          "height": 444
        },
        "id": "gyaJrGDBt_F-",
        "outputId": "835c976a-b96a-46d6-9b8a-bc51b18e2d79"
      },
      "execution_count": 16,
      "outputs": [
        {
          "output_type": "display_data",
          "data": {
            "image/png": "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\n",
            "text/plain": [
              "<IPython.core.display.Image object>"
            ]
          },
          "metadata": {}
        },
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "EventEase LangGraph workflow compiled successfully!\n"
          ]
        }
      ]
    },
    {
      "cell_type": "code",
      "source": [
        "tests = [\n",
        "    \"What is the catering price?\",\n",
        "    \"I want to organize a birthday party for 100 guests.\",\n",
        "    \"Good morning!\",\n",
        "    \"How should I plan a college farewell?\",\n",
        "    \"I want to arrange a wedding with 200 guests.\"\n",
        "]\n",
        "\n",
        "for msg in tests:\n",
        "    print(\"\\nCustomer:\", msg)\n",
        "\n",
        "    for step in graph.stream(\n",
        "        {\"message\": msg},\n",
        "        stream_mode=\"updates\"\n",
        "    ):\n",
        "        print(\"   \", step)"
      ],
      "metadata": {
        "colab": {
          "base_uri": "https://localhost:8080/"
        },
        "id": "-atNTsMTugHm",
        "outputId": "86c6721f-2c1e-44d0-de06-066a36f0a244"
      },
      "execution_count": 20,
      "outputs": [
        {
          "output_type": "stream",
          "name": "stdout",
          "text": [
            "\n",
            "Customer: What is the catering price?\n",
            "    {'classify': {'intent': 'event_faq'}}\n",
            "    {'faq': {'reply': 'Catering is Rs.\\u202f300.'}}\n",
            "\n",
            "Customer: I want to organize a birthday party for 100 guests.\n",
            "    {'classify': {'intent': 'booking'}}\n",
            "    {'booking': {'reply': 'Sure! To plan your birthday party for 100 guests, I need a few more details:\\n\\n1. Your name  \\n2. Event date  \\n3. Location  \\n4. Services you’d like (e.g., catering, music, décor)  \\n5. Your budget  \\n\\nOnce I have this, I’ll pull pricing, check availability, and give you a summary.'}}\n",
            "\n",
            "Customer: Good morning!\n",
            "    {'classify': {'intent': 'other'}}\n",
            "    {'other': {'reply': 'Hello! Welcome to EventEase AI. I can help you organize birthday parties, weddings, college events and corporate events.'}}\n",
            "\n",
            "Customer: How should I plan a college farewell?\n",
            "    {'classify': {'intent': 'booking'}}\n",
            "    {'booking': {'reply': 'Sure! To help plan your college farewell, I need a few details:\\n\\n1. Your name  \\n2. Number of guests  \\n3. Date of the event  \\n4. Location (venue or campus)  \\n5. Services you’d like (catering, music, decorations, etc.)  \\n6. Your budget range  \\n\\nOnce I have this, I’ll give you a summary and estimate.'}}\n",
            "\n",
            "Customer: I want to arrange a wedding with 200 guests.\n",
            "    {'classify': {'intent': 'booking'}}\n",
            "    {'booking': {'reply': 'Sure! To plan your wedding, I need a few details:\\n\\n1. Your name  \\n2. Date of the wedding  \\n3. Location (venue)  \\n4. Services you’d like (e.g., catering, décor, music)  \\n5. Your budget range  \\n\\nLet me know, and I’ll give you a summary and cost estimate.'}}\n"
          ]
        }
      ]
    }
  ]
}