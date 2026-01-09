import sys
import csv


def main():

        if len(sys.argv) < 3:
            sys.exit("Too few command-line arguments")
        elif len(sys.argv) > 3:
            sys.exit("Too many command-line arguments")


        try:
            with open(sys.argv[1],"r") as file, open(sys.argv[2], "w") as dat:
                reader = csv.DictReader(file)
                writer = csv.DictWriter(dat, fieldnames=["first", "last", "house"])
                writer.writeheader()

                for row in reader:
                        last,first = row["name"].split(",")
                        house = row["house"]
                        writer.writerow({"first": first.strip(), "last": last.strip(), "house": house})

        except FileNotFoundError:
            sys.exit("File does not exist")

main()



