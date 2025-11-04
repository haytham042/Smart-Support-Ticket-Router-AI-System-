from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

llm = ChatOllama(model="llama3.2")

prompt_template = """
You are a customer support ticket analyzer.
Given the ticket below, do the following:
1. Summarize the issue in one line.
2. Classify the category: Technical, Billing, Feature Request, Complaint.
3. Detect priority: High, Medium, Low.
4. Extract entities if mentioned: customer_name, account_number, product.

Ticket:
{ticket_text}

Return your answer in JSON format with keys:
summary, category, priority, entities
"""

prompt = ChatPromptTemplate.from_template(prompt_template)

def process_ticket(ticket):
    ticket_text = ticket.get("body") or ticket.get("description") or ticket.get("subject")
    
    chain = prompt | llm
    result = chain.invoke({"ticket_text": ticket_text})

    return result.content
