# 7. uma figura cujo ângulo e 80 graus. Imprima o seno, co-seno, tangente, secante, cp-secante, e co-tangente.

import math

angulo_graus = 80
angulo_radianos = math.radians(angulo_graus)
seno = math.sin(angulo_radianos)
cosseno = math.cos(angulo_radianos)
tangente = math.tan(angulo_radianos)

secante = 1 / cosseno
cosecante = 1 / seno
cotangente = 1 / tangente

print(f"Ângulo: {angulo_graus} graus")
print(f"Seno: {seno:.4f}")
print(f"Co-seno: {cosseno:.4f}")
print(f"Tangente: {tangente:.4f}")
print(f"Secante: {secante:.4f}")
print(f"Cosecante: {cosecante:.4f}")
print(f"Co-tangente: {cotangente:.4f}")