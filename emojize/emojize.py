import emoji


def main():
    unos = input("Input: ")
    ispis = emoji.emojize(unos, language="alias")
    print("Output:", ispis)

main()

