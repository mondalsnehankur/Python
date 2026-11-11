subjects = ["English", "Maths", "Science", "SST", "2nd Language"]
sub_copy = subjects.copy()

# --------------------------------------------------
# Append
# --------------------------------------------------
subjects.append("VeD")
print(f"List after appending VeD at the end: \n", subjects,'\n')

# --------------------------------------------------
# Insert
# --------------------------------------------------
subjects.insert(2,'Python')
print(f"List after inserting Python at 2nd index: {subjects} \n")

# --------------------------------------------------
# Remove
# --------------------------------------------------
subjects.remove('Python')
print(f"List after removing Python from 2nd index: {subjects} \n")

# --------------------------------------------------
# Sort
# --------------------------------------------------
subjects.sort()
print(f"The sorted array (Ascending) : \n {subjects} \n")

# --------------------------------------------------
# Reverse
# --------------------------------------------------
subjects.reverse()
# subjects[::-1]
print(f"The reversed array :\n {subjects} \n")

# --------------------------------------------------
# First n elements
# --------------------------------------------------
#frst_3 =
print(f"The first 3 subjects are: \n {subjects[0:3]}")

# --------------------------------------------------
# Last 2 elements
# --------------------------------------------------
print(f"The last 2 subjects are: \n {subjects[-1:-3:-1]}")

# --------------------------------------------------
# Copy of List
# --------------------------------------------------
print(f"The original list :\n {subjects} \n")
print(f"The copied list :\n {sub_copy}")

# --------------------------------------------------
# Count
# --------------------------------------------------
# To count how many a particular word appears in the list.
print(f"The word python appears {subjects.count("python")} in the list")
