import sys
import os
from PIL import Image
from PIL import ImageOps

def main():

    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")


    filename = sys.argv[1]
    datname = sys.argv[2]
    inp,inpext = os.path.splitext(filename)
    out, outext = os.path.splitext(datname)


    if inpext.lower() not in (".jpg",".png",".jpeg") or outext.lower() not in (".jpg",".png",".jpeg"):
        sys.exit("Invalid input")

    if inpext != outext:
        print("Input and output have diffrent extensions")

    try:
        photo = Image.open(filename)

    except FileNotFoundError:
        sys.exit("File does not exist")

    shirt = Image.open("shirt.png")
    photo = ImageOps.fit(photo, shirt.size)
    photo.paste(shirt,shirt)
    photo.save(datname)


main()
