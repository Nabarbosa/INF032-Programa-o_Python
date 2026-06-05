# Na usina de Angra dos Reis, os técnicos analisam a perda de massa de um material
# radioativo. Sabendo-se que este perde 25% de sua massa a cada 30 segundos, criar um
# programa que imprima o tempo necessário para que a massa deste material se torne
# menor que 0,10 gramas. O programa pode calcular o tempo para várias massas.

tempo = 0

qtd_material = float(input("Digite a quantidade de massa: "))

while qtd_material >= 0.10:
    qtd_material = qtd_material * 0.75
    tempo += 30

print(f"Tempo necessário para o processo é de: {tempo}")