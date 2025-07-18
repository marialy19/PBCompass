def pares_ate(n:int):
    num = 2
    while num <= n:
        yield num
        num += 2

for num in pares_ate(9):
    print(num)