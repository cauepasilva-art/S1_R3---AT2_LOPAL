numero = int(input("Digite um número inteiro: "))

#Basicamente vemos se o número é unicamente divisivel por 1 e ele mesmo
quantidade_de_divisores = 0

divisor_atual = 1

while divisor_atual <= numero:

    if numero % divisor_atual == 0:
        quantidade_de_divisores = quantidade_de_divisores + 1


    divisor_atual = divisor_atual + 1

if quantidade_de_divisores == 2:
    print("O número é PRIMO!")
else:
    print("O número NÃO é primo.")