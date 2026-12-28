try:
    a = float(input("Birinchi son: "))
    b = float(input("Ikkinchi son: "))
    amal = input("Amal (+, -, *, /): ")

    if amal == "+":
        natija = a + b
    elif amal == "-":
        natija = a - b
    elif amal == "*":
        natija = a * b
    elif amal == "/":
        natija = a / b
    else:
        raise ValueError("Noto'g'ri amal belgisi")
except ValueError as e:
    print("Xato:", e)
except ZeroDivisionError:
    print("Xato: nolga bo'lish mumkin emas!")
else:
    print("Natija:", natija)
finally:
    print("Kalkulyator yakunlandi")
