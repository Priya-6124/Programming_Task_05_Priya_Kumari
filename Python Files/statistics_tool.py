# statistics_tool.py

numbers = []

print("=== Number Statistics Tool ===")

for i in range(10):
    num = int(input(f"Enter number {i + 1}: "))
    numbers.append(num)

largest = max(numbers)
smallest = min(numbers)
total = sum(numbers)
average = total / len(numbers)

even_count = 0
odd_count = 0

for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("\n----- Statistics -----")
print(f"Numbers         : {numbers}")
print(f"Largest Number  : {largest}")
print(f"Smallest Number : {smallest}")
print(f"Sum             : {total}")
print(f"Average         : {average:.2f}")
print(f"Even Numbers    : {even_count}")
print(f"Odd Numbers     : {odd_count}")
