# from pathlib import Path
#
# folder = Path("project")
# folder.mkdir(exist_ok=True)          # create the folder
# file = folder.joinpath("notes.txt")  # or folder / "notes.txt"
# file.touch()                         # create file if absent

# # Writing (overwrites)
# with open("notes.txt", "w", encoding="utf-8") as f:
#   f.write("Line 1\n")
#
# # Reading the entire file at once
# with open("notes.txt", "r", encoding="utf-8") as f:
#   content = f.read()

# Task: Make a folder practice, make a file notes.txt inside it,
# write hello into it, and print the file's contents.

from pathlib import Path

folder = Path("practice")
folder.mkdir(exist_ok=True)
file = folder.joinpath("notes.txt")
file.touch()

with open("practice/notes.txt", "w") as fileText:
    fileText.write("hello\n")

with open("practice/notes.txt", "a") as fileText:
    fileText.write("world\n")

with open("practice/notes.txt", "a") as fileText:
    fileText.write("bye")

with open("practice/notes.txt", "r") as fileText:
    letter = "l"
    totalLetterCountInAll = 0
    amountOfLinesLetterIsIn = 0
    for line in fileText:
        if letter in line:
            amountOfLinesLetterIsIn += 1
        totalLetterCountInAll += line.count(letter)
        print(line.strip())
    print(totalLetterCountInAll)
    print(amountOfLinesLetterIsIn)
