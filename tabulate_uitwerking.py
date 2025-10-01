from tabulate import tabulate

kolommen = ["Naam", "Python", "SQL", "Java", "C#"]
data = [
    ["Alice", 8, 7, 6, 9],
    ["Bob", 9, 8, 7, 6],
    ["Charlie", 7, 9, 8, 7],
    ["Diana", 6, 8, 9, 8],
    ["Ethan", 9, 6, 7, 9],
    ["Fay", 8, 9, 6, 7],
]

def toon_leerlingen():
    print(tabulate(data, headers=kolommen, tablefmt="grid", showindex=True))

def voeg_leerling_toe():
    naam = input("Naam van de nieuwe leerling: ")
    #voor alle vakken vraag indivueel de punten op vanaf de 1(2e kolom)
    #want eerst bevat de naam
    punten = [int(input(f"Punten voor {vak}: ")) for vak in kolommen[1:]]
    data.append([naam] + punten)
    print(f"Leerling {naam} is toegevoegd.")


def wijzig_naam():
    toon_leerlingen()
    index = int(input("Index van de leerling wiens naam je wilt wijzigen: "))
    nieuwe_naam = input("Nieuwe naam: ")
    data[index][0] = nieuwe_naam

def wijzig_punt():
    for i, vak in enumerate(kolommen[1:], 1):
        print(f"{i}: {vak}")
    vak_index = int(input("Kies vak (nummer): "))
    toon_leerlingen()
    leerling_index = int(input("Kies leerling (index): "))
    nieuw_punt = int(input("Nieuwe punt: "))
    data[leerling_index][vak_index] = nieuw_punt

def verwijder_leerling():
    toon_leerlingen()
    index = int(input("Index van de leerling die je wilt verwijderen: "))
    verwijderd = data.pop(index)
    print(f"{verwijderd[0]} is verwijderd.")

# Menu
invoer = ""
while invoer != "stop":
    print("\n--- Leerlingenbeheer ---")
    print("1. Toon alle leerlingen")
    print("2. Voeg een leerling toe")
    print("3. Wijzig een naam")
    print("4. Wijzig een punt")
    print("5. Verwijder een leerling")
    print("Typ 'stop' om te stoppen")
    invoer = input("Maak een keuze: ")

    if invoer == "1":
        toon_leerlingen()
    elif invoer == "2":
        voeg_leerling_toe()
    elif invoer == "3":
        wijzig_naam()
    elif invoer == "4":
        wijzig_punt()
    elif invoer == "5":
        verwijder_leerling()
    elif invoer == "stop":
        print("Programma gestopt.")
