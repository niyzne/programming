# Write code to open a text file named `log.txt`, read it line by line, and
# count how many lines contain the word `"ERROR"` (case-sensitive).
# Print the final count after the file is closed.

# from pathlib import Path

# folder = Path("/")
# file = folder.joinpath("log.txt")

with open("log.txt", "r") as fileReading:
    errorCount = 0
    for line in fileReading:
        if "ERROR" in line:
            errorCount += 1
print(errorCount)
