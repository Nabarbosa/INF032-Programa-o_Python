# 3. Davinir não gosta de ir às aulas. Mas ele é obrigado a comparecer a pelo menos 75% delas. Ele quer saber
# quantas aulas pode faltar, sabendo que tem duas aulas por semana, durante quatro meses. Ajude o Davinir!

aulas = 2
semanas = 4 * 4
total_aulas = aulas * semanas
aulas_necessarias = total_aulas * 0.75
aulas_faltantes = total_aulas - aulas_necessarias

print(f"Total de aulas: {total_aulas}")
print(f"Aulas necessárias: {int(aulas_necessarias)}")
print(f"Aulas que pode faltar: {int(aulas_faltantes)}")