from tabulate import tabulate

kolommen = ["Naam", "Python", "SQL", "Java", "C#", "Totaal (op 40)"]
data = [
    ["Alice", 8, 7, 6, 9],
    ["Bob", 9, 8, 7, 6],
    ["Charlie", 7, 9, 8, 7],
    ["Diana", 6, 8, 9, 8],
    ["Ethan", 9, 6, 7, 9],
    ["Fay", 8, 9, 6, 7],
]

def bereken_totaal_rij(rij):
    return sum(rij[1:5])

def bereken_klasgemiddelde():
    aantal_leerlingen = len(data)
    gemiddelden = [0] * 4  # voor Python, SQL, Java, C#
    for rij in data:
        for i in range(4):
            gemiddelden[i] += rij[i+1]
    gemiddelden = [round(g / aantal_leerlingen, 2) for g in gemiddelden]
    totaal_gemiddeld = round(sum(gemiddelden), 2)
    return ["KLAS GEMIDDELDES"] + gemiddelden + [totaal_gemiddeld]

def toon_leerlingen():
    tabel = []
    for rij in data:
        totaal = bereken_totaal_rij(rij)
        tabel.append(rij + [totaal])
    tabel.append(bereken_klasgemiddelde())
    print(tabulate(tabel, headers=kolommen, tablefmt="grid", showindex=True))

def voeg_leerling_toe():
    naam = input("Naam van de nieuwe leerling: ")
    punten = [int(input(f"Punten voor {vak}: ")) for vak in kolommen[1:5]]
    data.append([naam] + punten)
    print(f"Leerling {naam} is toegevoegd.")

def wijzig_naam():
    toon_leerlingen()
    index = int(input("Index van de leerling wiens naam je wilt wijzigen: "))
    nieuwe_naam = input("Nieuwe naam: ")
    data[index][0] = nieuwe_naam

def wijzig_punt():
    for i, vak in enumerate(kolommen[1:5], 1):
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
