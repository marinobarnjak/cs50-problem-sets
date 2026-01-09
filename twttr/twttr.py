def main():
    unos = input("Input: ")
    print(shorten(unos))

def shorten(unos):

    novi = ""

    for u in unos:
        if u not in("a","e","i","o","u","A","E","I","O","U"):
            novi += u

    return novi

if __name__ == "__main__":
    main()
