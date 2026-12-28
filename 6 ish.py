products = [
    "olma:12000",
    "non:4000",
    "banan:25000",
    "sut:10000",
    "go'sht:85000"
]

ajratilgan = map(lambda p: p.split(":"), products)
qimmat = filter(lambda p: int(p[1]) > 15000, ajratilgan)

for nom, narx in qimmat:
    print(nom, "-", narx, "so'm")
