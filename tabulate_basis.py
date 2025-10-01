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

tabel = tabulate(data, headers=kolommen, tablefmt="grid")
print(tabel)