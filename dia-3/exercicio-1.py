def avaliar_aluno(n1: float, n2: float) -> str:
    if not (0 <= n1 <= 10 and 0 <= n2 <= 10):
        return "Notas inválidas!"

    media: float = (n1 + n2) / 2

    if 10 >= media >= 7:
        return "aprovado!"
    elif 7 > media >= 5:
        return "recuperação!"
    else:
        return "reprovado!"

n1 = float(input("Digite sua nota da primeira prova(0 a 10): \n"))
n2 = float(input("Digite sua nota da segunda prova(0 a 10): \n"))

print(avaliar_aluno(n1, n2))