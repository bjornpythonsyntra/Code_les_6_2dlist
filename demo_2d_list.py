from tabulate import tabulate

kolommen = ["Wiskunde", "Nederlands", "ICT"]
data = [
    [9, 8, 7],
    [7, 8, 9],
    [8, 8, 6],
]

tabel = tabulate(data, headers=kolommen, tablefmt="grid")

