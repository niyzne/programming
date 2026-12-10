# Write a loop that keeps asking Enter a score (or 'quit'): . 
# Each time the user types a whole number, add it to a running total. 
# When they type quit, stop and print Total: followed by the total. Ignore anything else.

# Example: the user types 5, abc, 10, quit, and the output is Total: 15.

total = 0

while True:
    userInput = input("Enter a score: ")
    if userInput.isnumeric():
        total += int(userInput)
    elif userInput == 'quit':
        print(f"total: {total}")
        break
    else:
        print("Incorrect input")
