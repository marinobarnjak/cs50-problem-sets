def main():
    while True:
        try:
            fraction = input("Fraction: ")
            s = convert(fraction)
            print(gauge(s))
            break
        except (ValueError, ZeroDivisionError):
            continue


def convert(fraction):
    x_str, y_str = fraction.split("/")

    x = int(x_str)
    y = int(y_str)

    if x <= 0 or y <= 0:
        raise ValueError

    if y == 0:
        raise ZeroDivisionError

    if x > y:
        raise ValueError

    percentage = round((x / y) * 100)
    if not 0 <= percentage <= 100:
        raise ValueError

    return percentage



def gauge(percentage):

    if(99 <= percentage <=100):
        return "F"
    elif(0 <= percentage <=1):
        return "E"
    else:
        return f"{percentage}%"

if __name__ == "__main__":
    main()
