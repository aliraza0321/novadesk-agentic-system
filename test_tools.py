from tools import build_tools

tools = {t.name: t for t in build_tools("E101")}

print("1. Balance      :", tools["get_my_leave_balance"].invoke({}))
print("2. Working days :", tools["count_working_days"].invoke(
    {"start_date": "2026-12-14", "end_date": "2026-12-23"}))
print("3. Bad dates    :", tools["count_working_days"].invoke(
    {"start_date": "14-12-2026", "end_date": "23-12-2026"}))
print("4. My tickets   :", tools["list_my_it_tickets"].invoke({})[:120], "...")
print("5. Own ticket   :", tools["get_it_ticket_status"].invoke({"ticket_id": "T-1001"})[:120], "...")
print("6. Other ticket :", tools["get_it_ticket_status"].invoke({"ticket_id": "T-1003"}))
print("7. Today        :", tools["get_today_date"].invoke({}))
print("8. Doc search   :", tools["search_company_docs"].invoke({"query": "sick leave policy"})[:300], "...")