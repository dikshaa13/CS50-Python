import inflect

p = inflect.engine()
list = []

try:
    while True:
        name = input("Name: ")
        list.append(name)
except EOFError:
    pass

print(f"\nAdieu, adieu, to {p.join(list)}")
