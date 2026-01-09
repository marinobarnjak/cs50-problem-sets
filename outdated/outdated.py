month = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

def main():
    while True:
        try:

            date = input("Date: ").strip()

            if "/" in date:
                mjesec,dan,godina = date.split("/")

                dan = int(dan)
                mjesec = int(mjesec)
                godina = int(godina)

                if mjesec > 13 or dan > 32:
                    raise ValueError

                print(f"{godina:04}-{mjesec:02}-{dan:02}")

                break

            else:
                mjesec,dan,godina = date.split(" ")

                if mjesec not in month:
                    raise ValueError
                else:
                    mjesec = month.index(mjesec) + 1

                if "," not in dan:
                    raise ValueError
                else:
                    dan = dan.replace(",","")
                    dan = int(dan)
                    if dan > 32:
                        raise ValueError

                    print(f"{godina:04}-{mjesec:02}-{dan:02}")

                break

        except ValueError:
            continue

main()
