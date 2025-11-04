from colorama import Fore
run = True
bag = []
print("välkommen rill påsen")

while run:
    print(Fore.CYAN + "Visa innehållet i påsen[V]")
    print("Spara påsen [S]")
    print("Avstula programmet [Q]")
    choice = input("Välj: ")
    if choice.lower()=="v":
        print("visa")
        print(bag)
    elif choice.lower()=="s":
        bag.append(input("Skriv vad du vill spara: "))
    elif choice.lower() == "q":
        run = False
    else:
        print("Felaktigt kommando, försök igen")


