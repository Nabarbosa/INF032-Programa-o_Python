# Questão 2 - Avaliação 1 - 2026

lista_produtos = []
lista_valores = []

for i in range(1, 6):
    nome_produto = input("Digite o nome do produto: ")
    valor = float(input("Digite o preço do produto: "))

    lista_produtos.append(nome_produto)
    lista_valores.append(valor)

faturamento_total = sum(lista_valores)
ticket_medio = faturamento_total / len(lista_produtos)

maior_venda = max(lista_valores)
indice = lista_valores.index(maior_venda)
produto_maior_venda = lista_produtos[indice]

menor_venda = min(lista_valores)

if ticket_medio >= 1200 and faturamento_total >= 6000:
    print("\nDesempenho: Excelente")
    print(f"Ticket médio: {ticket_medio:.2f}")
    print(f"Faturamento total: {faturamento_total:.2f}")
    print(f"Produto com maior venda: {produto_maior_venda}")

elif ticket_medio >= 700 and faturamento_total >= 3500:
    print("\nDesempenho: Bom")
    print(f"Ticket médio: {ticket_medio:.2f}")
    print(f"Faturamento total: {faturamento_total:.2f}")
    print(f"Produto com maior venda: {produto_maior_venda}")

else:
    print("\nDesempenho: Regular")
    print(f"Ticket médio: {ticket_medio:.2f}")
    print(f"Faturamento total: {faturamento_total:.2f}")
    print(f"Produto com maior venda: {produto_maior_venda}")

if maior_venda > (faturamento_total * 0.40):
    print(f"Alerta de concentração excessiva")
