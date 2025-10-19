ukoly = []

while True:
    print("\n1 - Přidat úkol")
    print("2 - Zobrazit úkoly")
    print("3 - Konec")
    volba = input("Zadej volbu: ")

    if volba == "1":
        ukol = input("Zadej nový úkol: ")
        ukoly.append(ukol)
        print("Úkol přidán.")
    elif volba == "2":
        if not ukoly:
            print("Žádné úkoly.")
        else:
            print("Tvůj seznam úkolů:")
            for i, u in enumerate(ukoly, 1):
                print(f"{i}. {u}")
    elif volba == "3":
        print("Ukončuji program.")
        break
    else:
        print("Neplatná volba.")
