amount = 50

while(amount != 0):

    if amount < 0:
        print("Change Owed:", abs(amount))
        break

    else:
        print("Amount Due:", amount)

    insert = int(input("Insert Coin:"))

    if insert in(25, 10, 5):
        amount -= insert


if amount == 0:
        print("Change Owed: 0")
