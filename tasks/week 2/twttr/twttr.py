text = input("Input: ")

vowels = ['a', 'A', 'e', 'E', 'i', 'I', 'o', 'O', 'u', 'U']

for letter in text:
    if letter in vowels:
        text = text.replace(letter, "")

print(f"Output: {text}")
