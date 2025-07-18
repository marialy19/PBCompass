import functools

def calcula_saldo(lancamentos) -> float:

    soma = list(map(lambda lancamento : lancamento[0] if lancamento[1] == 'C' else 0, lancamentos))
    soma = sum(soma)

    sub = functools.reduce(lambda soma, lancamento : soma - lancamento[0] if lancamento[1] == 'D' else soma, lancamentos, soma)

    return sub
    
l = [
    (200,'D'),
    (300,'C'),
    (100,'C'),
    (400,'D')
]

print(calcula_saldo(l))