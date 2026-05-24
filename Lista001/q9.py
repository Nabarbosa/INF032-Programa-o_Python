# 9. supondo um retângulo de 10cm de base e 5cm de altura, imprimir a seguinte saída perímetro: / área: / diagonal:

base = 10
altura = 5
perimetro = 2 * (base + altura)
area = base * altura
diagonal = (base ** 2 + altura ** 2) ** 0.5 # -> Raiz quadrada de (base^2 + altura^2)

print(f"Perímetro: {perimetro}")
print(f"Área: {area}")
print(f"Diagonal: {diagonal:.2f}")