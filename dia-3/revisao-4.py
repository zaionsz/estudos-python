def fatorial(n: int) -> int:
    if n < 0:
        return -1
    resultado = 1
    for i in range(1, n+1):
        resultado *= i
    return resultado

while True:
    num = int(input("digite o número que deseja fatorial(-1 para sair): \n"))
    if num == -1:
        break
    resposta = fatorial(num)
    if resposta == -1:
        print("digite um número válido!")
    else:
        print(f"o resultado é: {num}! = {resposta}")