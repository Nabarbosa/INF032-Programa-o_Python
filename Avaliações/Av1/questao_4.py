# Faça um programa que recebe uma string do usuário e informa se ela é um palíndromo.
# Um palíndromo é uma frase que, excluindo os espaços em branco, pode ser lida
# indiferentemente da esquerda para a direita e da direita para a esquerda. Alguns
# palíndromos conhecidos são: ovo, radar, a grama é amarga, a base to teto desaba.

frase = input("Digite uma frase: ")
frase = frase.replace(" ", "")

frase_invertida = frase[::-1]

if frase == frase_invertida:
    print(f"A frase '{frase}' e '{frase_invertida}' é um palíndromo.")
else:
    print(f"A frase '{frase}' e '{frase_invertida}' não é um palíndromo.")
