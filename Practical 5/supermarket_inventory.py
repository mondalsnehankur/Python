
import numpy as np

# 1. Create NumPy arrays
branches = np.array(["North", "South", "East", "West"])

products = np.array(["Rice", "Milk", "Bread", "Sugar", "Oil"])

stock = np.array([
    [50, 18, 12, 40, 10],
    [35, 25, 8, 30, 15],
    [60, 12, 20, 25, 18],
    [45, 20, 10, 50, 8]
])

prices = np.array([60, 30, 40, 45, 150])

minimum_stock = np.array([40, 20, 15, 30, 12])

print("MULTI-BRANCH SUPERMARKET INVENTORY ANALYSIS")
print("--------------------------------------------")

# 2. Display shape, dimensions and data type
print("\nStock Array:")
print(stock)

print("\nShape of stock array:", stock.shape)
print("Number of dimensions:", stock.ndim)
print("Data type:", stock.dtype)

# 3. Calculate total stock of each product
product_total = np.sum(stock, axis=0)

print("\nTotal stock of each product:")
for i in range(len(products)):
    print(products[i], ":", product_total[i])

# Calculate total stock held by each branch
branch_total = np.sum(stock, axis=1)

print("\nTotal stock of each branch:")
for i in range(len(branches)):
    print(branches[i], ":", branch_total[i])

# 4. Calculate inventory value using broadcasting
inventory_value = stock * prices

print("\nInventory value of each product at every branch:")
print(inventory_value)

# 5. Calculate total inventory value of each branch
branch_value = np.sum(inventory_value, axis=1)

print("\nTotal inventory value of each branch:")
for i in range(len(branches)):
    print(branches[i], ": Rs.", branch_value[i])

# Identify branch with highest inventory value
highest_index = np.argmax(branch_value)

print("\nBranch with highest inventory value:")
print(branches[highest_index])
print("Inventory Value: Rs.", branch_value[highest_index])

# 6. Identify branch-product combinations below minimum stock
print("\nProducts below minimum required stock:")

low_stock = stock < minimum_stock

row_indices, col_indices = np.where(low_stock)

for i, j in zip(row_indices, col_indices):
    print(branches[i], "-", products[j],
          "Stock:", stock[i, j],
          "Minimum:", minimum_stock[j])

# 7. Increase stock by 10% and round to whole numbers
updated_stock = np.round(stock * 1.10).astype(int)

print("\nStock after 10% increase:")
print(updated_stock)

# 8. Boolean mask for branches with inventory value above Rs. 8000
high_value_mask = branch_value > 8000

print("\nBranches with inventory value greater than Rs. 8000:")

for i in range(len(branches)):
    if high_value_mask[i]:
        print(branches[i], ": Rs.", branch_value[i])

# 9. Find the most valuable product overall
product_value = np.sum(inventory_value, axis=0)

print("\nTotal inventory value of each product:")
for i in range(len(products)):
    print(products[i], ": Rs.", product_value[i])

valuable_index = np.argmax(product_value)

print("\nMost valuable product overall:")
print(products[valuable_index])
print("Total Value: Rs.", product_value[valuable_index])

# 10. Sort branches in descending order of inventory value
sorted_indices = np.argsort(branch_value)[::-1]

print("\nBranches in descending order of inventory value:")

for i in sorted_indices:
    print(branches[i], ": Rs.", branch_value[i])
