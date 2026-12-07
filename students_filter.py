
from collections import defaultdict

# Step 1: Store student information
students = [
    {"name": "Ram", "roll": 1, "department": "Computer"},
    {"name": "Sita", "roll": 2, "department": "Civil"},
    {"name": "Hari", "roll": 3, "department": "Computer"},
    {"name": "Gita", "roll": 4, "department": "Electrical"},
    {"name": "Shyam", "roll": 5, "department": "Civil"},
    {"name": "Rita", "roll": 6, "department": "Computer"},
    {"name": "Mohan", "roll": 7, "department": "Electrical"},
    {"name": "Anita", "roll": 8, "department": "Computer"},
    {"name": "Bikash", "roll": 9, "department": "Civil"},
    {"name": "Nisha", "roll": 10, "department": "Computer"}
]

# Step 2: Create department groups
department_groups = defaultdict(list)

for student in students:
    department = student["department"]
    department_groups[department].append(student)

# Step 3: Display students in each department
print("STUDENTS GROUPED BY DEPARTMENT")

for department, student_list in department_groups.items():
    print(f"\nDepartment: {department}")

    for student in student_list:
        print(f"Name: {student['name']}, Roll No: {student['roll']}")

# Step 4: Count students in each department
print("\nTOTAL STUDENTS IN EACH DEPARTMENT")

for department, student_list in department_groups.items():
    print(f"{department}: {len(student_list)} students")

# Step 5: Find department with highest students
top_department = max(
    department_groups,
    key=lambda department: len(department_groups[department])
)

print("\nDepartment with Highest Students:", top_department)
print("Total Students:", len(department_groups[top_department]))
