def divisores (n: int) -> int:
    if n <= 0:
        return 0
    cont = 0
    for i in range(1, n+1):
        if n % i == 0:
            cont += 1
    return cont

numero = int(input("qual número deseja ver os divisores? \n"))
n_divisores = divisores(numero)
print(f"o número de divisores é {n_divisores}")