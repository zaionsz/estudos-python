def somar_pares(n0: int, n1: int) -> int:
    soma = 0
    if n0 > n1:
        return 0
    for i in range(n0, n1+1):
        if i % 2 == 0:
            soma += i
    return soma

inicio = int(input("digite o inicio do intervalo de números que deseja somar: \n"))
fim = int(input("digite o final do intervalo de números que deseja somar: \n"))
resultado = somar_pares(inicio, fim)
print(f"o resultado é {resultado}!")
