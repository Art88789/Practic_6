k = int(input())
for x in range(k // 5 + 1):
    for y in range(k // 7 + 1):
        if 5 * x + 7 * y == k:
            print("Можно")
            break
    else:
        continue
    break
else:
    print("Нельзя")
