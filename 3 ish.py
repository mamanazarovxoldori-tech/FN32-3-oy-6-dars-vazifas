try:
    sonlar = list(map(int, input("Sonlarni kiriting: ").split()))
    katta = list(filter(lambda x: x > 10, sonlar))
    print(katta)
except ValueError:
    print("Xato: faqat butun son kiriting!")
