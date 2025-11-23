A = float(input())
B = float(input())
C = float(input())
D = float(input())
E = float(input())
sides = [(C, D), (C, E), (D, E)]
может_пройти = False
for side in sides:
    if (side[0] <= A and side[1] <= B) or (side[0] <= B and side[1] <= A):
        может_пройти = True
        break

if может_пройти:
    print("Кирпич может пройти через отверстие.")
else:
    print("Кирпич не сможет пройти через отверстие.")
