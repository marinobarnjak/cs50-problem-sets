import sys
from datetime import date, datetime, time
import inflect
p = inflect.engine()

def convert(datum):

    try:
        rodenje = date.fromisoformat(datum)
    except ValueError:
        raise ValueError

    danas = date.today()

    delta = danas - rodenje

    minute = round(delta.total_seconds() / 60)
    rj = p.number_to_words(minute)
    rj = rj.replace(" and "," ")

    rj = rj.capitalize()
    return rj + " minutes"

def main():

    datum = input("Date of Birth: ")

    try:
        print(convert(datum))
    except ValueError:
        sys.exit("Invalid date")



if __name__ == "__main__":
    main()
