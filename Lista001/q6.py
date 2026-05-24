# 6. Se você correr 65 quilômetros em 3 horas, 23 minutos e 17 segundos, qual é a sua velocidade média em m/s?

distancia_km = 65
distancia_metros = distancia_km * 1000

horas = 3
minutos = 23
segundos = 17

total_segundos = (horas * 3600) + (minutos * 60) + segundos

velocidade_media = distancia_metros / total_segundos

print(f"A velocidade média é : {velocidade_media:.2f} m/s")