def calcular_frete(peso_kg: float, distancia_km: int) -> float:
    if peso_kg <= 0 or distancia_km <= 0:
        return -1.0
    preco = 10 + (distancia_km * 0.5)
    if 2 < peso_kg <= 10:
        preco += 15
    elif 10 < peso_kg:
        preco += 30
    return preco

peso = float(input("digite o peso do seu frete: \n"))
distancia = int(input("digite a distância do seu frete: \n"))
preco_total = calcular_frete(peso, distancia)
if preco_total == -1.0:
    print("Erro!")
else: 
    print(f"o valor do seu frete é {preco_total:.2f}")