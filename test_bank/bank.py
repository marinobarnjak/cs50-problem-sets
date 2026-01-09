
def main():
    greet = input("Greeting: ").strip().lower()
    print(value(greet))

def value(greeting):
    if greeting == "hello" or "hello" in greeting:
        return 0

    elif greeting[0] == "h":
        return 20

    else:
        return 100



if __name__ == "__main__":
    main()
