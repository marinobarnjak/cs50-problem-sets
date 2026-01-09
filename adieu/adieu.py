import inflect

def main():
    p = inflect.engine()
    names = [] #deklariram prznu listu


    try:
        while True:
            name = input("Name: ").strip()
            names.append(name) #ubacivam name na kraj liste

    except EOFError:
            print() #prije ispisa napravi novi red
            print("Adieu, adieu, to", p.join(names))


main()
