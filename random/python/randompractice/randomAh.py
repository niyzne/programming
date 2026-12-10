# Start with a list `shopping = ["milk", "bread", "eggs"]`. 
# Replace "bread" with "butter", append "apples" to the end, and print the
# second-to-last item in the list without hardcoding a positive index.

shopping = ["milk", "bread", "eggs"]
shopping[1] = "butter"
shopping.append("apples")
print(shopping[-2])
