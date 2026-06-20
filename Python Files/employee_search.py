# employee_search.py

employees = [
    "John",
    "Alice",
    "David",
    "Sophia",
    "Michael"
]

print("=== Employee Record Search ===")

search_name = input("Enter employee name to search: ")

found = False

for employee in employees:
    if employee.lower() == search_name.lower():
        found = True
        break

print("\n----- Search Result -----")

if found:
    print("Record Found")
else:
    print("Record Not Found")
