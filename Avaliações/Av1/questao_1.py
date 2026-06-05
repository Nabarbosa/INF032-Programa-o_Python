# 1- Sabendo-se que a ULA calcula a divisão através de subtrações sucessivas, criar um
# programa que calcule e imprima o resto da divisão de números inteiros lidos. suponha
# que os números lidos sejam positivos e que o dividendo seja maior que o divisor.

divisor = int(input("Digite um numero inteiro e positivo: "))
dividendo = int(input("Digite o dividendo: "))

while dividendo >= divisor:
    dividendo = dividendo - divisor

print(f"Resto da divisao eh {dividendo}")

