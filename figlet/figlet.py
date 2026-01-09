import sys
import random

from pyfiglet import Figlet

def main():

    figlet = Figlet()
    fonts = figlet.getFonts()


    if len(sys.argv) == 1:
        f = random.choice(fonts)
        figlet.setFont(font=f)
        unos = input("Input: ")
        print(figlet.renderText(unos))

    if len(sys.argv) == 2:
        sys.exit("Invalid usage")

    elif len(sys.argv) == 3:
        if sys.argv[1] != "-f" or sys.argv[1] != "--font" and sys.argv[2] not in fonts:
            sys.exit("Invalid usage")


        unos = input("Input: ")
        f = sys.argv[2]
        figlet.setFont(font=f)
        print(figlet.renderText(unos))


main()
