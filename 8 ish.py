try:
    baholar = list(map(int, input("Baholar (5, 4, 3): ").split(", ")))

    for baho in baholar:
        if baho < 1 or baho > 5:
            raise ValueError("Baho 1 dan 5 gacha bo'lishi kerak")

    yaxshi = list(filter(lambda x: x >= 4, baholar))
    print(yaxshi)
except ValueError as e:
    print("Xato:", e)
