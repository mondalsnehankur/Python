
# Main program for Student Result Management System

import result_module
import accept_marks

m1, m2, m3 = accept_marks.marks()

total = result_module.calculate_total(m1, m2, m3)
percentage = result_module.calculate_percentage(total, 300)
grade = result_module.calculate_grade(percentage)
result = result_module.check_result(percentage)

print("===== STUDENT RESULT =====")
print("Total Marks:", total)
print("Percentage:", percentage, "%", sep="")
print("Grade:", grade)
print("Result:", result)
