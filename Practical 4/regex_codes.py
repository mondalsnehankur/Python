# --------------------------------------------------
# # Python Regular Expressions – 10 Programs
#
# This notebook contains solutions to all 10 regular-expression exercises. Run the code cells one by one in Jupyter Notebook or VS Code.
#
# **Module used:** `re` (Python's built-in regular-expression module).
# --------------------------------------------------
import re

# --------------------------------------------------
# ## 1. Extract all numbers using `re.findall()`
# --------------------------------------------------
text = "The students scored 85, 92 and 78 marks."

numbers = re.findall(r"\\d+", text)

print("Numbers:", numbers)


# --------------------------------------------------
# ## 2. Check whether a sentence starts with `Python` using `^` and `re.search()`
# --------------------------------------------------
sentence = input("Enter a sentence: ")

if re.search(r"^Python", sentence):
    print("The sentence starts with Python.")
else:
    print("The sentence does not start with Python.")


# --------------------------------------------------
# ## 3. Extract all vowels using a character set `[]` and `re.findall()`
# --------------------------------------------------
text = "Regular expressions are useful."

vowels = re.findall(r"[aeiou]", text, re.IGNORECASE)

print("Vowels:", vowels)


# --------------------------------------------------
# ## 4. Split a string at commas, semicolons, or colons using `re.split()`
# --------------------------------------------------
text = "Apple,Banana;Orange:Grapes"

fruits = re.split(r"[,;:]", text)

print("Fruits:", fruits)


# --------------------------------------------------
# ## 5. Replace multiple spaces with one space using `re.sub()`
# --------------------------------------------------
text = "Python   is    very     easy"

result = re.sub(r" +", " ", text)

print("Result:", result)


# --------------------------------------------------
# ## 6. Replace `cat` with `dog` and count replacements using `re.subn()`
# --------------------------------------------------
text = "cat and cat are playing with another cat"

result, count = re.subn(r"cat", "dog", text)

print("Updated string:", result)
print("Number of replacements:", count)


# --------------------------------------------------
# ## 7. Find all email addresses using `re.compile()`
# --------------------------------------------------
text = "Contact us at abc@gmail.com or support@yahoo.com."

email_pattern = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}")

emails = email_pattern.findall(text)

print("Email addresses:", emails)


# --------------------------------------------------
# ## 8. Extract all word characters using the special sequence `\w`
# --------------------------------------------------
text = "Python_123!"

characters = re.findall(r"\\w", text)

print("Word characters:", characters)


# --------------------------------------------------
# ## 9. Validate a 10-digit mobile number
#
# The regular expression uses:
# - `^` – start of the string
# - `[6-9]` – first digit must be from 6 to 9
# - `\\d{9}` – exactly nine more digits
# - `$` – end of the string
#
# Together, `^[6-9]\\d{9}$` matches exactly 10 digits, starting with 6, 7, 8, or 9.
# --------------------------------------------------
mobile = input("Enter a 10-digit mobile number: ")

if re.search(r"^[6-9]\\d{9}$", mobile):
    print("Valid mobile number.")
else:
    print("Invalid mobile number.")


# --------------------------------------------------
# ## 10. Find words beginning with `P` using `re.findall()` and `\b`
# --------------------------------------------------
text = "Python is powerful and popular for programming."

words = re.findall(r"\\bP\\w*", text)

print("Words beginning with P:", words)

