sample = 1,2,3,4,5,6,7,8,9

# --------------------------------------------------
# Sort
# --------------------------------------------------
print(f"The sorted tuple is :\n {sample[::-1]}")

# --------------------------------------------------
# Count frequency
# --------------------------------------------------
for i in sample:
   print(f"The element {i} occurs : {sample.count(i)}")

# --------------------------------------------------
# Palindrome
# --------------------------------------------------
tup1 = 'n','a','m','a','n'
tup_pal = tup1[::-1]

if tup1 == tup_pal:
   print(f"The word {tup1} is Palindrome.")
else:
   print(f"The word {tup1} is Not Palindrome.")

# --------------------------------------------------
# Print the common elements in both the Tuple
# --------------------------------------------------
n = 1,2,3,4,5,6,7,8,9,10
e = 2,4,6,8,10

for i in e:
   c=0
   for j in n:
      if j == i:
         c+=1
   if c>0:
      print(f"The element {i} is present {c} times.")
