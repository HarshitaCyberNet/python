# day6.py

marks = []

# Input marks for 5 subjects
for i in range(1, 6):
    mark = float(input(f"Enter marks for Subject {i}: "))
    marks.append(mark)

# Calculate total and percentage
total = sum(marks)
percentage = total / 5

# Determine grade
if percentage >= 90:
    grade = "A"
elif percentage >= 75:
    grade = "B"
elif percentage >= 60:
    grade = "C"
else:
    grade = "D"

# Display results
print("\nMarks:", marks)
print("Total Marks:", total)
print(f"Your percentage is {percentage:.2f}%. Grade: {grade}")