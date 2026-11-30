from langchain_groq import ChatGroq

from backend.config import (
    groq_api_key,
    LLM_MODEL,
    temperature,
    max_tokens_output,
    validate_config
)

from backend.rag.retriever import retrieve_documents
from backend.agents.prompts import support_prompt

validate_config()

llm = ChatGroq(
    model = LLM_MODEL,
    api_key= groq_api_key,
    temperature=temperature,
    max_tokens= max_tokens_output
)

def generate_response(question: str):
    if not question or not question.strip():
        raise ValueError("Customer question cannot be empty.")

    documents = retrieve_documents(
        query=question
    )
    if not documents:
        return {
            "answer": "I could not find relevant information in TechStore's available policies. I recommend contacting human support.",
            "sources": []
        }

    context = "\n\n".join(
        document.page_content
        for document in documents
    )

    prompt_value = support_prompt.invoke({
        "context": context,
        "question": question
    })

    response = llm.invoke(prompt_value)

    # return response.content
    if "could not find this information" in response.content.lower():
        return {
            "answer": response.content,
            "sources": []
        }
    
    sources = []

    for document in documents:
        source = {
            "filename": document.metadata.get("filename"),
            "page": document.metadata.get("page_number")
        }

        if source not in sources:
            sources.append(source)

    return {
        "answer": response.content,
        "sources": sources
    }
