import sys
import csv
from tabulate import tabulate

if len(sys.argv) != 2:
    sys.exit("Usage: python pizza.py FILENAME")

filename = sys.argv[1]

if not filename.endswith(".csv"):
    sys.exit("Not a CSV file")

try:
    with open(filename) as file:
        reader = csv.reader(file)
        table = [row for row in reader]   # ovdje ide red po red
except FileNotFoundError:
    sys.exit("File does not exist")

print(tabulate(table[1:], headers=table[0], tablefmt="grid"))
