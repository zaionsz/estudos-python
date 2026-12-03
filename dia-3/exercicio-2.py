qtn = 0
soma = 0
while True:
    n = int(input("digite um numero para a soma (0 para encerrar): \n"))
    if n == 0:
        break
    soma = n + soma
    qtn = 1 + qtn

print(f"a soma total é {soma} e a quantidade de números é {qtn}")
