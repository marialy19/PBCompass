a = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
b = []

for n in range(len(a)):
    if a[n] % 2 != 0:
        b.append(a[n])

print(b)