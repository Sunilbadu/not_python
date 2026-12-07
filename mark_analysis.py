
students = [
    {
        "name": "Ram",
        "roll": 1,
        "department": "Computer",
        "marks": [85, 90, 78, 95, 80]
    },
    {
        "name": "Shyam",
        "roll": 2,
        "department": "IT",
        "marks": [75, 82, 88, 90, 85]
    },
    {
        "name": "Sita",
        "roll": 3,
        "department": "Computer",
        "marks": [89, 95, 92, 87, 90]
    },
    {
        "name": "Hari",
        "roll": 4,
        "department": "IT",
        "marks": [70, 75, 80, 85, 90]
    }
]


# Function to calculate grade
def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    else:
        return "F"


# Function to display student performance
def display_performance(student, total, average, grade):
    print("Roll No:", student["roll"])
    print("Name:", student["name"])
    print("Department:", student["department"])
    print("Total Marks:", total)
    print("Average Marks:", round(average, 2))
    print("Grade:", grade)
    print("-" * 40)


# Initialize variables
total_class_marks = 0
total_class_subjects = 0
highest_average = -1
topper = ""


# Process each student
for student in students:

    total = sum(student["marks"])
    average = total / len(student["marks"])

    grade = calculate_grade(average)

    # Calculate class total
    total_class_marks += total
    total_class_subjects += len(student["marks"])

    # Find topper
    if average > highest_average:
        highest_average = average
        topper = student["name"]

    # Display student details
    display_performance(student, total, average, grade)


# Display final class results
class_average = total_class_marks / total_class_subjects

print("\n========== CLASS SUMMARY ==========")
print("Class Average:", round(class_average, 2))
print("Class Topper:", topper)
print("Highest Average:", highest_average)
