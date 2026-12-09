def main():
    fuel = get_fuel()
    percentage(fuel)

def get_fuel():
    while True:
        try:
            fraction = input("Fraction: ")
            n, d = fraction.split("/")
            n, d = int(n), int(d)
            if n > d:
                continue
            if n/d < 0:
                raise ValueError
        except ValueError:
            continue
        except ZeroDivisionError:
            continue
        else:
            break
    fuel = round((n / d) * 100)
    return fuel

def percentage(fuel):
    if fuel <= 1:
        print("E")
    elif fuel >= 99:
        print("F")
    else:
        print(fuel, "%", sep="")

main()
