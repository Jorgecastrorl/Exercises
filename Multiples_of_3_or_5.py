# Se listarmos todos os números naturais menores que 10 que são múltiplos de 3
# ou 5, obtemos 3, 5, 6 e 9. A soma desses múltiplos é 23.
# Complete a solução para que ela retorne a soma de todos os múltiplos de 3
# ou 5 menores que o número fornecido.
# Além disso, se o número for negativo, retorne 0.
# Observação: Se um número for múltiplo de 3 e 5, conte-o apenas uma vez.


def mult_3(number):
    return number % 3 == 0


def mult_5(number) -> bool:
    return number % 5 == 0


def solution(number):
    numbers = []

    for i in range(0, number):
        if mult_3(i) or mult_5(i):
            numbers.append(i)
    sum_ = sum(numbers)

    return 0 if sum_ < 0 else sum_


print(solution(10))
