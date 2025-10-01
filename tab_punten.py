from tabulate import tabulate

kolommen = ["Wiskunde","Frans","Engels","Geschiedenis","ICT"]
punten = [
    [8,5,7,9,10],
    [9,6,9,7,9],
    [6,9,8,5,7]
]
def voeg_rij_toe():
    rij_punten = []
    for vak in kolommen:
        punt = int(input(f"geef je punt in voor {vak}"))
        rij_punten.append(punt)
    punten.append(rij_punten)

print(punten[-1])

#voeg_rij_toe()
#tabel = tabulate(punten,headers=kolommen,tablefmt="grid")
#print(tabel)