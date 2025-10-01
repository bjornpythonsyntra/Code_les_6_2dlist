from tabulate import  tabulate
personen = [
    ["naam","leeftijd","geslacht","hobby"],
    ["Emma", 28, "Vrouw", "Schilderen"],
    ["Liam", 34, "Man", "Fietsen"],
    ["Sofie", 22, "Vrouw", "Lezen"],
    ["Noah", 30, "Man", "Koken"],
    ["Mila", 26, "Vrouw", "Fotografie"],
    ["Lucas", 40, "Man", "Gitaar spelen"]
]
kolommen = personen[0]
werk_data = personen[1:]

tabel = tabulate(werk_data,headers=kolommen,tablefmt="plain",showindex=True)
print(tabel)