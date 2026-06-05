# Faça um programa que calcule o menor número possível de notas (cédulas) que um
# valor, inserido pelo usuário, pode ser decomposto. As notas consideradas são de 100,
# 50, 20, 10, 5, 2 e 1.

valor = float(input("Digite um valor: "))

nota100 = 0
nota50 = 0
nota20 = 0
nota10 = 0
nota5 = 0
nota2 = 0
nota1 = 0

while valor > 0:
    if(valor >= 100):
        valor-=100
        nota100+=1
    if(valor >= 50):
        valor-=50
        nota50+=1
    if(valor >= 20):
        valor-=20
        nota20+=1
    if(valor >= 10):
        valor-=10
        nota10+=1
    if(valor >= 5):
        valor-=5
        nota5+=1
    if(valor >= 2):
        valor-=2
        nota2+=1
    if(valor >= 1):
        valor-=1
        nota1+=1

print(f"Quantidade total de notas 100 : {nota100}")
print(f"Quantidade total de notas 50 : {nota50}")
print(f"Quantidade total de notas 20 : {nota20}")
print(f"Quantidade total de notas 10 : {nota10}")
print(f"Quantidade total de notas 5 : {nota5}")
print(f"Quantidade total de notas 2 : {nota2}")
print(f"Quantidade total de notas 1 : {nota1}")