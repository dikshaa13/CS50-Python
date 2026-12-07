question = input("What is the Answer to the Great Question of Life, the Universe and Everything? ")
question = question.lower().strip()

match question:
    case "42" | "forty two" | "forty-two":
        print("Yes")
    case _:
        print("No")
