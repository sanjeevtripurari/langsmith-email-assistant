# LangSmith Email Assistant

A simple AI-powered Email Analysis Assistant built using **LangChain**, **Google Gemini**, **FastAPI**, and **LangSmith**.

The application analyzes customer support emails and generates:

* Sentiment Analysis
* Email Category
* Priority Level
* Professional Response Draft

This project demonstrates:

* LangChain Prompt Templates
* Gemini LLM Integration
* FastAPI REST API
* LangSmith Tracing & Observability
* Dataset-based Evaluation

---

# Architecture

```text
Client
  |
  v
FastAPI
  |
  v
LangChain
  |
  v
Gemini 2.5 Flash
  |
  v
LangSmith
```

---

# Project Structure

```text
langsmith-email-assistant/
│
├── app.py
├── requirements.txt
├── .env
│
├── prompts/
│   └── email_prompt.txt
│
├── datasets/
│   └── emails.json
│
└── README.md
```

---

# Features

The AI extracts the following information from an email:

### Sentiment

Examples:

* Positive
* Neutral
* Negative

### Category

Examples:

* Billing
* Technical
* Account Access
* Subscription
* General Inquiry

### Priority

Examples:

* Low
* Medium
* High
* Critical

### Professional Reply

Automatically generates a professional customer support response.

---

# Example

## Input

```text
Hello Team,

I paid for the premium plan yesterday but I still cannot access the advanced features.

Please help urgently.

Thanks,
John
```

## Output

```json
{
  "result": {
    "sentiment": "Negative",
    "category": "Billing",
    "priority": "High",
    "reply": "Dear John, thank you for contacting us..."
  }
}
```

---

# Prerequisites

* Python 3.10+
* Google Gemini API Key
* LangSmith API Key

---

# Installation

Clone the repository:

```bash
git clone https://github.com/sanjeevtripurari/langsmith-email-assistant.git

cd langsmith-email-assistant
```

Create virtual environment:

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv

source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY

LANGSMITH_API_KEY=YOUR_LANGSMITH_API_KEY

LANGSMITH_TRACING=true

LANGSMITH_PROJECT=EmailAssistantDemo
```

---

# Running the Application

Start the FastAPI server:

```bash
uvicorn app:app --reload
```

Server:

```text
http://127.0.0.1:8000
```

---

# API Endpoint

## Analyze Email

### Endpoint

```http
POST /analyze
```

### Request

```json
{
  "email": "My payment failed yesterday and I cannot access premium features."
}
```

### Response

```json
{
  "result": "Sentiment: Negative\nCategory: Billing\nPriority: High\nReply: ..."
}
```

---

# Testing Using Curl

```bash
curl -X POST \
http://127.0.0.1:8000/analyze \
-H "Content-Type: application/json" \
-d '{
"email":"My payment failed yesterday and I cannot access premium features."
}'
```

---

# LangSmith Integration

This project automatically sends traces to LangSmith.

Every request generates a trace containing:

* Prompt
* Model Invocation
* Input
* Output
* Execution Time

Open LangSmith dashboard:

https://smith.langchain.com

Navigate to:

```text
Projects
 └── EmailAssistantDemo
```

You can inspect:

* Runs
* Traces
* Inputs
* Outputs
* Latency
* Errors

---

# Evaluation Dataset

Sample evaluation dataset:

```json
[
  {
    "email": "My payment failed",
    "expected": "Billing"
  },
  {
    "email": "App crashes on startup",
    "expected": "Technical"
  }
]
```

Stored in:

```text
datasets/emails.json
```

The dataset can be uploaded to LangSmith for evaluation and experimentation.

---

# Technologies Used

* FastAPI
* LangChain
* LangSmith
* Google Gemini 2.5 Flash
* Python
* dotenv

---

# Author

Sanjeev Tripurari
