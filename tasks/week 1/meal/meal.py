def main():
    time = input("What time is it? ").strip()

    # support 12-hour times
    if time.endswith("a.m.") or time.endswith("p.m."):
        clock, period = time.split(" ")
        hour = convert(clock)

        if period == "a.m." and hour == 12:
            hour = 0
        elif period == "p.m" and hour < 12:
            hour += 12
    else:
        hour = convert(time)

    if 7 <= hour <= 8:
        print("breakfast time")
    elif 12 <= hour <= 13:
        print("lunch time")
    elif 18 <= hour <= 19:
        print("dinner time")

def convert(time):
    hours, minutes = time.split(":")
    return int(hours) + float(minutes) / 60

if __name__ == "__main__":
    main()
