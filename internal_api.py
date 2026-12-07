"""Mock internal APIs (HR + IT systems).

In a real company, each function would call an HTTP API, for example:
    requests.get(f"{BASE_URL}/leave/{employee_id}", headers=...)
The rest of the project would not need to change.
"""
from datetime import date

EMPLOYEES = {
    "E101": {"name": "Ayesha Khan", "department": "Engineering"},
    "E102": {"name": "Usman Tariq", "department": "Finance"},
    "E103": {"name": "Sara Malik", "department": "HR"},
}

LEAVE_BALANCES = {
    "E101": {"annual": 14, "sick": 8, "casual": 4},
    "E102": {"annual": 6, "sick": 10, "casual": 2},
    "E103": {"annual": 18, "sick": 9, "casual": 6},
}

TICKETS = {
    "T-1001": {"employee_id": "E101", "summary": "VPN not connecting from home",
               "priority": "high", "status": "In Progress",
               "assigned_to": "IT Desk (Hamza)", "created": "2026-11-18"},
    "T-1002": {"employee_id": "E101", "summary": "Request for a second monitor",
               "priority": "low", "status": "Open",
               "assigned_to": "Unassigned", "created": "2026-11-20"},
    "T-1003": {"employee_id": "E102", "summary": "Cannot access shared finance drive",
               "priority": "medium", "status": "Resolved",
               "assigned_to": "IT Desk (Maria)", "created": "2026-11-10"},
}

_next_ticket_number = 1004


def get_leave_balance(employee_id: str) -> dict:
    balance = LEAVE_BALANCES.get(employee_id)
    if balance is None:
        return {"status": "error", "message": f"Employee {employee_id} not found"}
    return {"status": "ok", "employee_id": employee_id, "balance_days": balance}


def get_ticket(ticket_id: str, employee_id: str) -> dict:
    ticket_id = ticket_id.strip().upper()
    ticket = TICKETS.get(ticket_id)
    if ticket is None:
        return {"status": "error", "message": f"Ticket {ticket_id} not found"}
    if ticket["employee_id"] != employee_id:  # authorization check
        return {"status": "error", "message": "Access denied: this ticket belongs to another employee"}
    return {"status": "ok", "ticket_id": ticket_id, **ticket}


def list_tickets(employee_id: str) -> dict:
    mine = [{"ticket_id": tid, **t} for tid, t in TICKETS.items()
            if t["employee_id"] == employee_id]
    return {"status": "ok", "count": len(mine), "tickets": mine}


def create_ticket(employee_id: str, summary: str, priority: str = "medium") -> dict:
    global _next_ticket_number
    priority = priority.lower().strip()
    if priority not in {"low", "medium", "high"}:
        priority = "medium"
    ticket_id = f"T-{_next_ticket_number}"
    _next_ticket_number += 1
    TICKETS[ticket_id] = {
        "employee_id": employee_id, "summary": summary, "priority": priority,
        "status": "Open", "assigned_to": "Unassigned",
        "created": date.today().isoformat(),
    }
    return {"status": "ok", "ticket_id": ticket_id, "priority": priority,
            "message": "Ticket created successfully"}