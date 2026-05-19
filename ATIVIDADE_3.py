nome = input("Digite o seu nome: ")

# Usa o len para conta a quantidade de elementos mais o proximo do nome
for i in range(1, len(nome) + 1):
    print(nome[:i])
