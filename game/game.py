import random

def main():

    while True:
        n = input("Level: ")
        if n.isdigit():
            n = int(n)
            cilj = random.randint(1,n)
            break
    while True:
        pokusaj = input("Guess: ")
        if pokusaj.isdigit() and int(pokusaj) != 0:
             pokusaj = int(pokusaj)
             cilj = int(cilj)
             if cilj == pokusaj:
                print("Just right!")
                break

             if pokusaj > cilj:
                print("Too large!")

             if pokusaj < cilj:
                print("Too small!")



main()
