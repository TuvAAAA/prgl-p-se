
run = True
bag = []
max_items = 10
print("välkommen till påsen")


while run:
    
    print("Visa innehållet i påsen[V]")
    print("Spara påsen [S]")
    print("Avstula programmet [Q]")
    print("Hitta saker [F]")
    print("Gör en switcha rou [R]")
    print("Ta bort något [D]")
    print("visa numrerad lista[L]")

    choice = input("Välj: ")
    if choice.lower()=="v":
        print("visa")
        
        print(bag)
    elif choice.lower()=="s":
        if len(bag)>=max_items:
            print("för mycket saker ta bort något")
        else:
            bag.append(input("Skriv vad du vill spara: "))
        
    elif choice.lower() == "q":
        run = False
    elif choice.lower()=="f":
        query = input("Vad vill du söka efter: ")
        if query.lower()in bag:
            print(f"hittade {query} i påsen")
    elif choice.lower()=="d":
        item = input("vad vill du ta bort?: ")
        if item in bag:
            bag.remove(item)
            print(f"{item} har tagits bort")
    elif choice.lower()=="r":
        sv = bag.reverse()
        print(f"{bag}")
    elif choice.lower()=="l":
        for i in range(len(bag)):
            print(f"{i+1}. {bag[i]}")
    else:
        print("Felaktigt kommando, försök igen")
    

