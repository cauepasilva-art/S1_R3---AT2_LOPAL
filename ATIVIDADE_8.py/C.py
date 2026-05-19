L = [5, 7, 2, 9, 4, 1, 3]
menor_valor = L[0]
for numero in L:
    if numero < menor_valor:
        menor_valor = numero

print("c) Menor valor da lista:", menor_valor)