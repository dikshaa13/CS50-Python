text = input("camelCase: ")

snake_case = ""

for letter in text:
    snake_case += "_" + letter.lower() if letter.isupper() else letter

print(f"snake_case: {snake_case}")
