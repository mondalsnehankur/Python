
import numpy as np

# 1. Create NumPy arrays
students = np.array(["Ananya", "Rahul", "Priya", "Karan", "Meera"])

subjects = np.array(["Python", "DBMS", "Mathematics"])

marks = np.array([
    [85, 78, 90],
    [65, 72, 68],
    [92, 88, 95],
    [55, 60, 58],
    [78, 85, 80]
])

# 2. Display marks of all students
print("STUDENT PERFORMANCE ANALYSIS")
print("--------------------------------")

print("\nMarks of all students:")
print(marks)

print("\nMarks of first three students:")
print(marks[:3])

# 3. Calculate average marks in each subject
average = np.mean(marks, axis=0)

print("\nAverage marks in each subject:")
for i in range(len(subjects)):
    print(subjects[i], ":", average[i])

# 4. Calculate total marks obtained by each student
total = np.sum(marks, axis=1)

print("\nTotal marks of each student:")
for i in range(len(students)):
    print(students[i], ":", total[i])

# 5. Identify the student with highest total marks
highest_index = np.argmax(total)

print("\nStudent with highest total marks:")
print(students[highest_index])
print("Total Marks:", total[highest_index])

# 6. Students who scored more than 80 in Python
print("\nStudents scoring more than 80 in Python:")

python_students = students[marks[:, 0] > 80]

print(python_students)

# 7. Display students in descending order of total marks
sorted_indices = np.argsort(total)[::-1]

print("\nStudents in descending order of total marks:")

for i in sorted_indices:
    print(students[i], ":", total[i])
