def send_auto_reply(ticket, analysis_result):
    customer_email = ticket.get("sender", "customer@example.com")
    ticket_id = ticket.get("id", "N/A")

    print(f"✉️ Sending auto-reply to {customer_email}:")
    print(f"  Hello, your request has been received successfully. Ticket number: #{ticket_id}")