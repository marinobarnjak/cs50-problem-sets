def main():
    ...
    time = input("What time is it?")
    h = convert(time)
    if h >= 7.0 and h <= 8.0: print("breakfast time")
    elif h >= 12.0 and h <= 13.0: print("lunch time")
    elif h >= 18.0 and h <= 19.0: print("dinner time")


def convert(time):
    ...
    hours, mins = time.split(":")
    time = float(hours) + float(mins)/60
    return time


if __name__ == "__main__":
    main()
