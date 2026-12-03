def eh_primo(n:int) -> bool:
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

n = int(input("qual numero deseja saber se é primo? \n"))
resultado = eh_primo(n)
print(f"{resultado}")    
        
        