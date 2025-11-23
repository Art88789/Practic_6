import math
n = int(input())
k = int(input())
m = int(input())
t = 2 * n
s = math.ceil(t / k)
time = s * m
print(time)
