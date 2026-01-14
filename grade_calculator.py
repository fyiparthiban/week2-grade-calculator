# Student Grade Calculator
# Week 2 Project – Control Flow & Data Structures
# Name: Parthiban
# Description:
# This program calculates grades for multiple students
# using conditionals, loops, lists, and error handling.

print("=" * 50)
print("      STUDENT GRADE CALCULATOR")
print("=" * 50)
def calculate_grade(average):
    if average >= 90:
        return "A", "Excellent!"
    elif average >= 80:
        return "B", "Very Good!"
    elif average >= 70:
        return "C", "Good"
    elif average >= 60:
        return "D", "Needs Improvement"
    else:
        return "F", "Failed"

def get_valid_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter {subject} marks (0–100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input! Enter numbers only.")
while True:
    try:
        num_students = int(input("Enter number of students: "))
        if num_students > 0:
            break
        else:
            print("Enter a positive number.")
    except ValueError:
        print("Invalid input! Enter a whole number.")
student_names = []
student_results = []
for i in range(num_students):
    print(f"\n--- Student {i + 1} ---")
    
    name = input("Enter student name: ")
    while name.strip() == "":
        print("Name cannot be empty!")
        name = input("Enter student name: ")
    
    math = get_valid_marks("Math")
    science = get_valid_marks("Science")
    english = get_valid_marks("English")
    
    average = (math + science + english) / 3
    grade, comment = calculate_grade(average)
    
    student_names.append(name)
    student_results.append((average, grade, comment))

print("\n" + "=" * 50)
print("            RESULTS SUMMARY")
print("=" * 50)
print(f"{'Name':<15} {'Avg':<6} {'Grade':<6} Comment")
print("-" * 50)

for i in range(num_students):
    avg, grade, comment = student_results[i]
    print(f"{student_names[i]:<15} {avg:<6.1f} {grade:<6} {comment}")
averages = [result[0] for result in student_results]

class_avg = sum(averages) / len(averages)
highest = max(averages)
lowest = min(averages)

print("\n" + "=" * 50)
print("          CLASS STATISTICS")
print("=" * 50)
print(f"Class Average: {class_avg:.1f}")
print(f"Highest Average: {highest:.1f}")
print(f"Lowest Average: {lowest:.1f}")
