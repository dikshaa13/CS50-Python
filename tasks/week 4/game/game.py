from random import randint

while True:
    try:
        level = int(input("Level: "))
        if level <= 0:
            raise ValueError
        n = randint(1, level)
        break
    except ValueError:
        pass

while True:
    try:
        guess = int(input("Guess: "))
        if guess <= 0:
            raise ValueError
        if guess < n:
            print("Too small!")
            continue
        elif guess > n:
            print("Too large!")
            continue
        else:
            print("Just right!")
            break
    except ValueError:
        pass
