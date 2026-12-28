def close_tickets(tickets):
    results = []
    for ticket in tickets:
        if ticket["status"] == "Pending":
            action = ticket.get("required_action", "Not recorded")
            results.append((ticket["id"], "REJECTED: pending. Required: " + action))
        elif not ticket.get("resolution_code"):
            results.append((ticket["id"], "REJECTED: resolution code missing"))
        elif not ticket.get("note", "").strip():
            results.append((ticket["id"], "REJECTED: closing note missing"))
        else:
            ticket["status"] = "Closed"
            results.append((ticket["id"], "CLOSED"))
    return results
