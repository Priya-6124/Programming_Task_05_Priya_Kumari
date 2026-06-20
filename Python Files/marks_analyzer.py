# marks_analyzer.py

marks = []

print("=== Student Marks Analyzer ===")

for i in range(5):
    mark = float(input(f"Enter marks for Student {i + 1}: "))
    marks.append(mark)

highest_marks = max(marks)
lowest_marks = min(marks)
average_marks = sum(marks) / len(marks)

print("\n----- Results -----")
print(f"Marks Entered : {marks}")
print(f"Highest Marks : {highest_marks}")
print(f"Lowest Marks  : {lowest_marks}")
print(f"Average Marks : {average_marks:.2f}")
