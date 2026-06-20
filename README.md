# Programming Task 05: Arrays, Lists & Data Processing

# Objective

The objective of this task is to understand how data is stored, processed, searched, and analyzed using Python Lists. These concepts are widely used in software development, automation, data analysis, and cybersecurity applications.

This task consists of the following programs:

1. Student Marks Analyzer
2. Employee Record Search
3. Number Statistics Tool
4. Cyber Security Log Analyzer
5. Blacklisted IP Checker

---

# Part A: Student Marks Analyzer

## Description

This program accepts marks of five students from the user and stores them in a Python list.

The program then calculates:

* Highest Marks
* Lowest Marks
* Average Marks

## Concepts Used

* Lists
* Loops
* User Input
* max()
* min()
* sum()

## Sample Output

```text
Enter marks for Student 1: 78
Enter marks for Student 2: 85
Enter marks for Student 3: 92
Enter marks for Student 4: 67
Enter marks for Student 5: 88

Highest Marks : 92
Lowest Marks  : 67
Average Marks : 82.00
```

## Learning Outcome

Learned how to store numerical data in lists and perform basic statistical analysis.

---

# Part B: Employee Record Search

## Description

This program stores employee names in a list and allows the user to search for a specific employee.

Employees stored:

* John
* Alice
* David
* Sophia
* Michael

The program displays:

* Record Found
* Record Not Found

## Concepts Used

* Lists
* Linear Search
* Loops
* String Comparison

## Sample Output

```text
Enter employee name to search: Sophia

Record Found
```

## Learning Outcome

Learned how searching works using loops and conditional statements.

---

# Part C: Number Statistics Tool

## Description

This program accepts ten numbers from the user and calculates:

* Largest Number
* Smallest Number
* Sum
* Average
* Count of Even Numbers
* Count of Odd Numbers

## Concepts Used

* Lists
* Loops
* Mathematical Operations
* Conditional Statements

## Sample Output

```text
Largest Number  : 90
Smallest Number : 10
Sum             : 450
Average         : 45.00
Even Numbers    : 6
Odd Numbers     : 4
```

## Learning Outcome

Learned how to process data and generate useful statistics from user input.

---

# Part D: Cyber Security Log Analyzer

## Description

This program analyzes login attempt records stored in a list.

Login Records:

* Success
* Failed
* Failed
* Success
* Failed
* Success

The program displays:

* Total Login Attempts
* Successful Logins
* Failed Logins

## Concepts Used

* Lists
* Loops
* Counters
* Cybersecurity Monitoring

## Sample Output

```text
Total Login Attempts : 6
Successful Logins    : 3
Failed Logins        : 3
```

## Why Monitoring Failed Logins Is Important

Monitoring failed login attempts is a critical cybersecurity practice because:

* Detects unauthorized access attempts.
* Identifies brute-force attacks.
* Helps track suspicious activities.
* Protects user accounts and sensitive data.
* Enables quick response to security incidents.
* Improves overall system security.

Cybersecurity professionals continuously analyze login logs to detect threats and secure systems from attackers.

## Learning Outcome

Learned how real-world security systems analyze authentication logs and user activities.

---

# Part E: Blacklisted IP Checker

## Description

This program stores a list of blacklisted IP addresses and checks whether a user-entered IP address exists in the blacklist.

Blacklisted IPs:

* 192.168.1.10
* 10.0.0.5
* 172.16.1.100
* 192.168.0.50

The program displays:

* IP Found in Blacklist
* IP Not Found

## Concepts Used

* Lists
* Linear Search
* Cybersecurity Concepts
* String Comparison

## Sample Output

```text
Enter an IP Address: 10.0.0.5

IP Found in Blacklist
```

## Learning Outcome

Learned how cybersecurity tools use blacklists to identify suspicious or malicious IP addresses.

---

# Folder Structure

```text
Programming_Task_05_Priya/

│
├── marks_analyzer.py
├── employee_search.py
├── statistics_tool.py
├── log_analyzer.py
├── blacklist_checker.py
│
├── Screenshots/
│   ├── marks_output.png
│   ├── employee_output.png
│   ├── statistics_output.png
│   ├── log_output.png
│   └── blacklist_output.png
│
└── README.md
```

---

# Key Concepts Learned

During this task, the following concepts were practiced:

## Python Lists

Used lists to store:

* Student marks
* Employee records
* Numbers
* Login attempts
* Blacklisted IP addresses

## Searching Techniques

Implemented Linear Search to locate:

* Employee names
* IP addresses

## Data Processing

Performed:

* Maximum value calculation
* Minimum value calculation
* Average calculation
* Sum calculation
* Counting operations

## Cybersecurity Concepts

Learned:

* Log Monitoring
* Authentication Analysis
* Failed Login Detection
* IP Blacklisting
* Security Monitoring

---

# Conclusion

This task provided practical experience in storing, processing, and analyzing data using Python Lists. The concepts learned are foundational for software development, automation, data analytics, and cybersecurity applications.

The programs demonstrate how real-world systems process information such as user records, numerical data, authentication logs, and network security information.

These skills form the basis for developing more advanced applications and cybersecurity tools in the future.
