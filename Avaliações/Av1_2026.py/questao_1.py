# Questão 1 - Avaliação 1 - 2026

nome = input("Digite teu nome completo: ")
idade = int(input("Digite tua idade: "))
nota_tecnica = float(input("Digite a tua nota tecnica: "))
nota_entrevista = float(input("Digite a tua nota da entrevista: "))

dicionario = {
    "nome" : nome,
    "idade" : idade,
    "nota_tecnica" : nota_tecnica,
    "nota_entrevista" : nota_entrevista
}

partes = nome.lower().split()

nome = partes[0]
sobrenome = partes[1]
ultimo_sobrenome = partes[2]

pf = (0.7 * nota_tecnica) + (0.3 * nota_entrevista)

totalChar = len(nome) + len(sobrenome) + len(ultimo_sobrenome)

login = nome + '_' + ultimo_sobrenome

if totalChar < 10:
    print("Alerta de nome curto!")

if pf >= 85 and idade >= 18:
    print(f"Aprovado(a) {login} de pontuação final {pf:.2f}")

elif pf >= 70 and idade >= 18:
    print(f"No Banco de Talentos {login} de pontuação final {pf:.2f}")

else:
    print(f"Reprovado(a) {login} de pontuação final {pf:.2f}")