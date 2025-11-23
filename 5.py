start = input("Введите начальную позицию коня ")
end = input("Введите конечную позицию коня ")
start_x = ord(start[0]) - ord('a') + 1
start_y = int(start[1])
end_x = ord(end[0]) - ord('a') + 1
end_y = int(end[1])

dx = abs(end_x - start_x)
dy = abs(end_y - start_y)
if (dx == 2 and dy == 1) or (dx == 1 and dy == 2):
    print("Ход корректен.")
else:
    print("Ход некорректен.")
