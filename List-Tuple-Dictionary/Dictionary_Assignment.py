# --------------------------------------------------
# # Dictionary Operations in Python
#
# This notebook contains solutions to both dictionary programs.
# --------------------------------------------------
# --------------------------------------------------
# ## Program 1: Student Details
#
# Create a dictionary, display it, update marks, add a city, display keys and values, check whether `course` exists, and create a copy.
# --------------------------------------------------
# Program 1: Student Details

student = {
    "name": "Rahul",
    "age": 20,
    "course": "MCA",
    "marks": 85
}

# Display the dictionary
print("Original dictionary:", student)

# Update the marks
student["marks"] = 92
print("After updating marks:", student)

# Add a new key city
student["city"] = "Delhi"
print("After adding city:", student)

# Display all keys and values
print("\nKeys:")
print(student.keys())

print("Values:")
print(student.values())

# Check whether the key course exists
if "course" in student:
    print("\nThe key 'course' exists.")
else:
    print("\nThe key 'course' does not exist.")

# Create a copy of the dictionary
student_copy = student.copy()
print("Copied dictionary:", student_copy)

# --------------------------------------------------
# ## Program 2: Employee Details
#
# Increase salary by 5000, add experience, remove department using `pop()`, display remaining pairs using `items()`, and display the number of elements using `len()`.
# --------------------------------------------------
# Program 2: Employee Details

employee = {
    "name": "Amit",
    "salary": 30000,
    "department": "IT"
}

print("Original dictionary:", employee)

# Increase the salary by 5000
employee["salary"] = employee["salary"] + 5000
print("After salary increase:", employee)

# Add a new key experience
employee["experience"] = "2 years"
print("After adding experience:", employee)

# Remove department using pop()
employee.pop("department")
print("After removing department:", employee)

# Display remaining key-value pairs using items()
print("\nRemaining key-value pairs:")
for key, value in employee.items():
    print(key, ":", value)

# Display the total number of elements
print("\nTotal number of elements:", len(employee))
