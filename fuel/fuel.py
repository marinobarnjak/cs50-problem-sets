def main():

    percentage = get_perc()

    if percentage.isdigit():
        print(percentage,"%")
    else:
        print(percentage)

def get_perc():
    while True:
        try:
            fraction = input("Fraction: ")
            x,y = fraction.split("/")
            percentage = (int(x) / int(y)) * 100
            percentage = round(percentage)

            if(percentage > 100 or percentage < 0):
                raise ValueError

            if(99 <= percentage <=100):
                return "F"
            elif(0 <= percentage <=1):
                return "E"

            else:
                return f"{percentage}%"

        except (ValueError, ZeroDivisionError):
            fraction = input("Fraction: ")


main()
