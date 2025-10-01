import random
from tabulate import tabulate

# Genereer de 2D-tabel
#werking hiervan zien we later
data = [[round(random.uniform(0, 100), 4) for _ in range(4)] for _ in range(5)]
headers = ["cat1","cat2","cat3","cat4"]
tabel = tabulate(data,headers=headers,tablefmt="grid")
tabel2 = tabulate(data,headers=headers,tablefmt="grid",floatfmt=".0f")

print(tabel)
print("--------------------")
print(tabel2)