MIN_NOTE_LENGTH = 10


def close_tickets(tickets):
    results = []
    for ticket in tickets:
        if ticket["status"] == "Closed":
            results.append((ticket["id"], "REJECTED: already closed"))
        elif ticket["status"] == "Pending":
            action = ticket.get("required_action", "Not recorded")
            results.append((ticket["id"], "REJECTED: pending. Required: " + action))
        elif not ticket.get("resolution_code"):
            results.append((ticket["id"], "REJECTED: resolution code missing"))
        elif len(ticket.get("note", "").strip()) < MIN_NOTE_LENGTH:
            results.append((ticket["id"], "REJECTED: closing note missing or too short"))
        else:
            ticket["status"] = "Closed"
            results.append((ticket["id"], "CLOSED"))
    return results
