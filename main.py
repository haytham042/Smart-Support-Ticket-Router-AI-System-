from modules import intake, analyzer, router, auto_reply
import json
import time
from pathlib import Path

data_path = Path("data/sample_tickets.json")

with open(data_path, "r") as f:
    tickets = json.load(f)

for ticket in tickets:
    print(f"\n📩 Receiving new ticket: {ticket.get('subject', ticket.get('body'))}")

    # 1️ Analysis
    analysis = analyzer.process_ticket(ticket)
    print("🤖 Ticket analysis:", analysis)

    # 2️ Routing
    router.route_ticket(ticket, analysis)

    # 3️Initial reply
    auto_reply.send_auto_reply(ticket, analysis)

    print("-" * 60)
    time.sleep(1)