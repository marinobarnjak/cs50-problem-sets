def main():
    items = {}
    num = 1

    while True:
        try:
            item = input().upper()

            if item in items:
                num += 1
            else:
                num = 1

            items[item] = num

        except (KeyError,EOFError):
            break

    for item, num in sorted(items.items()):
        print(num, item)

main()
