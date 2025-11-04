def route_ticket(ticket, analysis_result):
    """
    Based on the classified category, print the appropriate team for the ticket.
    Later, it can be expanded to send an automatic email or an API call.
    """
    import json
    try:
        analysis = json.loads(analysis_result)
        category = analysis.get("category", "General")
    except:
        category = "General"

    # Routing table
    routing_table = {
        "Technical": "tech_support@company.com",
        "Billing": "billing@company.com",
        "Feature Request": "product@company.com",
        "Complaint": "customer_relations@company.com",
        "General": "support@company.com"
    }

    assigned_team = routing_table.get(category, "support@company.com")
    print(f"📤 Ticket routed to: {assigned_team}")