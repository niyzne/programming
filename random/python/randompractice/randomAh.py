# Start with a list `shopping = ["milk", "bread", "eggs"]`. 
# Replace "bread" with "butter", append "apples" to the end, and print the
# second-to-last item in the list without hardcoding a positive index.

shopping = ["milk", "bread", "eggs"]
shopping[1] = "butter"
shopping.append("apples")
print(shopping[-2])

# Using the shopping list from prevous question, write a `for` loop with `range()`
# that prints the items in reverse order, numbered starting from
# 1 (e.g., `1. apples`, `2. eggs`, etc.).

for n, i in enumerate(range(len(shopping)-1, -1, -1), start=1):
    print(f"{n}. {shopping[i]}")
