s = input("Введите координаты клетки ")
color = "белая" if (ord(s[0]) + int(s[1])) % 2 == 0 else "черная"
print(f"Клетка {square} {color}.")
