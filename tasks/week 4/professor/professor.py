from random import randint

def main():
    score = 0
    n = get_level()

    for i in range(10):
        x = generate_integer(n)
        y = generate_integer(n)

        count = 0
        for j in range(3):
            try:
                problem = int(input(f"{x} + {y} = "))
                count += 1
                if problem == x + y:
                    score += 1
                    break
                else:
                    if count == 3:
                        print(f"{x} + {y} = {x + y}")
                    else:
                        print("EEE")
            except ValueError:
                print("EEE")

    print(f"Score: {score}")

def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level not in (1, 2, 3):
                raise ValueError
            else:
                return level
        except ValueError:
            pass

def generate_integer(level):
    lower = 0 if level == 1 else 10 ** (level - 1)
    upper = (10 ** level) -1
    return randint(lower, upper)

if __name__ == "__main__":
    main()
