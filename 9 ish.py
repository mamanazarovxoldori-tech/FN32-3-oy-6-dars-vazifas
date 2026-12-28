users = [
    "ali:ali@gmail.com",
    "vali:valigmail.com",
    "sobir:sobir@yahoo.com",
    "bakir:bakirgmail.com",
    "jalil:jalil@gmail.com"
]

togri = []

for user in users:
    try:
        ism, email = user.split(":")
        if "@" not in email or "." not in email:
            raise ValueError(f"{ism}: email noto'g'ri ({email})")
        togri.append(ism)
    except ValueError as e:
        print("Xato:", e)

print("To'g'ri emailli foydalanuvchilar:", togri)
