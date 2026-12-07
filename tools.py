"""All tools the agent can use."""
import json
from datetime import date, datetime, timedelta

from langchain.tools import tool

import internal_api
import rag


def build_tools(employee_id: str) -> list:
    """Create the tools for ONE logged-in employee."""
    retriever = rag.get_retriever()

    # ---------- Tool 1: RAG over internal documents ----------
    @tool
    def search_company_docs(query: str) -> str:
        """Search TechNova's internal documents: HR leave policy, IT support guide
        and company FAQ (working hours, remote work, expenses, insurance, learning
        budget). Use this for ANY question about rules, policies, procedures or
        how-to steps. Input must be a short, clear search query."""
        results = retriever.invoke(query)
        if not results:
            return "No relevant documents found."
        return "\n\n".join(
            f"[Source: {d.metadata.get('source', 'unknown')}]\n{d.page_content}"
            for d in results
        )

    # ---------- Tools 2-5: internal APIs (live data) ----------
    @tool
    def get_my_leave_balance() -> str:
        """Get the CURRENT user's remaining leave balance in days (annual, sick,
        casual) from the HR system. Use when the user asks about their own leave
        balance or whether they have enough leave days."""
        return json.dumps(internal_api.get_leave_balance(employee_id))

    @tool
    def list_my_it_tickets() -> str:
        """List all IT support tickets created by the CURRENT user, with status.
        Use when the user asks about 'my tickets' without giving a ticket ID."""
        return json.dumps(internal_api.list_tickets(employee_id))

    @tool
    def get_it_ticket_status(ticket_id: str) -> str:
        """Get the status of ONE IT ticket by its ID (format like T-1001).
        Only works for tickets owned by the current user."""
        return json.dumps(internal_api.get_ticket(ticket_id, employee_id))

    @tool
    def create_it_ticket(summary: str, priority: str = "medium") -> str:
        """Create a NEW IT support ticket for the current user. Use ONLY when the
        user clearly asks to raise/create a ticket. 'summary' is a short problem
        description. 'priority' must be one of: low, medium, high."""
        return json.dumps(internal_api.create_ticket(employee_id, summary, priority))

    # ---------- Tools 6-7: helpers (LLMs are bad at dates and counting) ----------
    @tool
    def get_today_date() -> str:
        """Get today's date (YYYY-MM-DD) and weekday. Use this before any date
        calculation, or when the user says 'today', 'tomorrow' or 'next week'."""
        today = date.today()
        return f"{today.isoformat()} ({today.strftime('%A')})"

    @tool
    def count_working_days(start_date: str, end_date: str) -> str:
        """Count working days (Monday to Friday) between two dates, INCLUDING both
        dates. Dates must be in YYYY-MM-DD format. Does not know public holidays."""
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
        except ValueError:
            return "Error: dates must be in YYYY-MM-DD format."
        if end < start:
            return "Error: end_date is before start_date."
        days, current = 0, start
        while current <= end:
            if current.weekday() < 5:  # Monday=0 ... Friday=4
                days += 1
            current += timedelta(days=1)
        return (f"{days} working days between {start_date} and {end_date} "
                f"(inclusive; weekends excluded; public holidays not considered).")

    return [
        search_company_docs, get_my_leave_balance, list_my_it_tickets,
        get_it_ticket_status, create_it_ticket, get_today_date, count_working_days,
    ]