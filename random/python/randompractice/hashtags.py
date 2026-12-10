# Write a function `format_tags` that takes a list of lowercase strings
# (e.g., `["python", "coding", "exam"]`) and returns a single string with
# each tag prefixed by `#` and separated by spaces (e.g., `"#python #coding #exam"`)

def format_tags(words):
    newString = ""
    for word in words:
        newString += f"#{word} "
    return newString.strip()

wordlist = ["python", "coding", "exam"]
print(format_tags(wordlist))
