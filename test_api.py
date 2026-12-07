import internal_api as api

print("1. Own balance           :", api.get_leave_balance("E101"))
print("2. Own ticket            :", api.get_ticket("T-1001", "E101"))
print("3. Other's ticket (deny) :", api.get_ticket("T-1003", "E101"))
print("4. My tickets            :", api.list_tickets("E101")["count"], "tickets")
print("5. Create ticket         :", api.create_ticket("E101", "VPN not working", "high"))
print("6. My tickets now        :", api.list_tickets("E101")["count"], "tickets")
print("7. Unknown employee      :", api.get_leave_balance("E999"))