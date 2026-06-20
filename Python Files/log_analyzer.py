# ==========================================================
# Program Name : Cyber Security Log Analyzer
# Author       : Priya
# Description  : Analyzes login attempt records and displays
#                total, successful, and failed login attempts.
# ==========================================================

print("=" * 50)
print("         CYBER SECURITY LOG ANALYZER")
print("=" * 50)

# List storing login attempts
login_attempts = [
    "Success",
    "Failed",
    "Failed",
    "Success",
    "Failed",
    "Success"
]

# Initialize counters
successful_logins = 0
failed_logins = 0

# Process each login attempt
for attempt in login_attempts:
    if attempt == "Success":
        successful_logins += 1
    elif attempt == "Failed":
        failed_logins += 1

# Calculate total attempts
total_attempts = len(login_attempts)

# Display results
print("\nLogin Attempt Records:")
for i, attempt in enumerate(login_attempts, start=1):
    print(f"Attempt {i}: {attempt}")

print("\n" + "-" * 50)
print("LOGIN ANALYSIS REPORT")
print("-" * 50)

print(f"Total Login Attempts : {total_attempts}")
print(f"Successful Logins    : {successful_logins}")
print(f"Failed Logins        : {failed_logins}")

print("\n" + "-" * 50)
print("CYBER SECURITY IMPORTANCE")
print("-" * 50)

print("""
Monitoring failed login attempts is important because:

1. It helps detect unauthorized access attempts.
2. Multiple failed logins may indicate a brute-force attack.
3. Security teams can identify suspicious user activity.
4. It helps protect sensitive systems and user accounts.
5. Early detection allows administrators to take preventive action.
6. Failed login patterns can reveal compromised credentials.

Cybersecurity professionals continuously monitor authentication
logs to ensure systems remain secure and protected from attackers.
""")
