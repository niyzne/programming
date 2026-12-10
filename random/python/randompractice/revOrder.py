# shopping = ["milk", "butter", "eggs", "apples"]

# Write a for loop using range() that prints the
# items in reverse order, numbered from 1, like this:

# 1. apples
# 2. eggs
# 3. butter
# 4. milk

shopping = ["milk", "butter", "eggs", "apples"]

for n, i in enumerate(range(len(shopping)-1, -1, -1), start=1):
    print(f"{n}. {shopping[i]}")
