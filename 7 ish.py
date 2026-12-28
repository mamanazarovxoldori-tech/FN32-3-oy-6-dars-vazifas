sozlar = input("Gap kiriting: ").split()

uzun = list(filter(lambda s: len(s) > 5, sozlar))
qolgan = list(filter(lambda s: len(s) <= 5, sozlar))

print("Uzun so'zlar:", uzun)
print("Qolgan so'zlar:", " - ".join(qolgan))
