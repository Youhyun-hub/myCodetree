n, m = map(int, input().split())

d = []
t = []
for _ in range(n):
    direction, time = input().split()
    d.append(direction)
    t.append(int(time))

d2 = []
t2 = []
for _ in range(m):
    direction, time = input().split()
    d2.append(direction)
    t2.append(int(time))

# Please write your code here.
a = 0
b = 0

for i in range(n):
    if d[i] == 'L':
        a -= t[i]
        # print('a: ', i, a)
    else:
        a += t[i]
        # print('a: ', i, a)

    if a == b:
        break

    for j in range(m):
        if d2[j] == 'L':
            b -= t2[j]
            # print('b: ', j, b)
        else:
            b += t2[j]
            # print('b: ', j, b)

        if i == n and j == m:
            print(-1)

print(a+1)