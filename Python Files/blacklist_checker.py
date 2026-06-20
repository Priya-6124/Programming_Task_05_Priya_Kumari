# blacklist_checker.py

blacklisted_ips = [
    "192.168.1.10",
    "10.0.0.5",
    "172.16.1.100",
    "192.168.0.50"
]

print("=== Blacklisted IP Checker ===")

ip_address = input("Enter an IP Address: ")

found = False

for ip in blacklisted_ips:
    if ip == ip_address:
        found = True
        break

print("\n----- Result -----")

if found:
    print("IP Found in Blacklist")
else:
    print("IP Not Found")
