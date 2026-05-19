n = int(input("Digite a quantidade de termos que você quer: "))

termo_atual = 1
proximo_termo = 1
contador = 0

while contador < n:
    print(termo_atual)

    auxiliar = termo_atual + proximo_termo
    termo_atual = proximo_termo
    proximo_termo = auxiliar

    contador = contador + 1