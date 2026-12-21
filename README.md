
# AI Customer Support Assistant

A customer support application built using Python, LangGraph, RAG, FastAPI, Streamlit, and PostgreSQL.

The main idea behind this project is to handle common customer queries through an AI assistant. It can answer questions about store policies, retrieve order details, create support tickets, and submit escalation requests.

## Features

- **Policy Questions:** Answers customer questions using TechStore policy PDFs with RAG.
- **Order Tracking:** Retrieves order details using an order number and registered email.
- **Ticket Creation:** Creates support tickets for damaged or defective products after customer confirmation.
- **Ticket Status:** Allows customers to check their ticket status using a ticket ID.
- **Escalation:** Customers can submit unresolved issues for human support review.
- **Escalation Status:** Retrieves escalation details using an escalation ID.
- **Source References:** Displays the policy document and page used to generate an answer.

## Tech Stack

- Python
- LangChain and LangGraph
- Groq API (`openai/gpt-oss-20b`)
- FastAPI
- Streamlit
- PostgreSQL
- SQLAlchemy
- ChromaDB
- Sentence Transformers (`all-MiniLM-L6-v2`)

## How It Works

The application uses LangGraph to decide how to handle an incoming customer query.

For policy-related questions, the RAG pipeline retrieves relevant chunks from the policy documents stored in ChromaDB. The retrieved context is passed to the LLM to generate an answer.

For order tracking, ticket management, and escalation requests, the application uses database operations through SQLAlchemy and PostgreSQL.

Streamlit provides the chat interface, while FastAPI handles backend requests.

## Project Structure

```text
AI Customer Support Assistant/
│
├── backend/
│   ├── agents/
│   ├── api/
│   ├── database/
│   ├── rag/
│   └── main.py
│
├── frontend/
│   └── app.py
│
├── data/
│   ├── documents/
│   └── chroma_db/
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd "AI Customer Support Assistant"
```

### 2. Create and activate virtual environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
DATABASE_URL=postgresql://username:password@localhost:5432/techstore_support
```

Use your own PostgreSQL credentials. Do not upload the `.env` file to GitHub.

### 5. Start the backend

```bash
uvicorn backend.main:app --reload
```

Backend: `http://127.0.0.1:8000`

API documentation: `http://127.0.0.1:8000/docs`

### 6. Start the frontend

Open another terminal and run:

```bash
streamlit run frontend/app.py
```

## Testing

I tested the application with different customer scenarios, including:

- Policy questions and questions not covered by the available documents.
- Order lookup with correct and incorrect email addresses.
- Ticket creation, confirmation, cancellation, and status checking.
- Escalation submission, cancellation, and status checking.
- Invalid order, ticket, and escalation IDs.
- Empty API requests and missing customer information.

## Current Limitations

- Conversation history is currently maintained in memory, so restarting the backend clears active sessions.
- Escalation requests are stored in the database with a pending status. Automatic human-agent notification is not implemented yet.
- Email format validation and persistent session management can be improved.

## Author

**Rishabh Suratiya**

MCA Student | Interested in Generative AI, Agentic AI, and RAG-based applications.
