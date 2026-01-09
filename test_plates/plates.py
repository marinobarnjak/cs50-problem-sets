def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):

    if not s.isalnum():
        return False
    if not s[0:2].isalpha():
        return False
    if not 2 <= len(s) <= 6:
        return False

    seen = False
    for ch in s:
        if ch.isdigit():
            if not seen:
                if ch == '0':
                    return False
                seen =  True


        else:
            if seen:
                return False

    return True

if __name__ == "__main__":
    main()
