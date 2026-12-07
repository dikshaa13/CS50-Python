expression = input("Expression: ")

x, y, z = expression.split(" ")

x = int(x)
z = int(z)


if y == "+":
    print(float(x + z))
elif y == "-":
    print(float(x - z))
elif y == "*":
    print(float(x * z))
elif y == "/":
    number = float(x / z)
    print(round(number, 1))
else:
    print("Enter a valid expression")

