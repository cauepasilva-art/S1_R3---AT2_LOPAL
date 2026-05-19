# --- VALIDAÇÃO DO NOME ---
nome = input("Digite seu nome (maior que 3 caracteres): ")
# len(nome) conta quantas letras o nome tem
while len(nome) <= 3:
    print("Erro! O nome precisa ter mais que 3 caracteres.")
    nome = input("Digite seu nome novamente: ")


# --- VALIDAÇÃO DA IDADE ---
idade = int(input("Digite sua idade (entre 0 e 150): "))
while idade < 0 or idade > 150:
    print("Erro! A idade precisa estar entre 0 e 150.")
    idade = int(input("Digite sua idade novamente: "))


# --- VALIDAÇÃO do SALÁRIO ---
salario = float(input("Digite seu salário (maior que zero): "))
while salario <= 0:
    print("Erro! O salário precisa ser maior que zero.")
    salario = float(input("Digite seu salário novamente: "))


# --- VALIDAÇÃO DO SEXO ---
sexo = input("Digite seu sexo ('f' ou 'm'): ")
while sexo != "f" and sexo != "m":
    print("Erro! Digite apenas 'f' ou 'm'.")
    sexo = input("Digite seu sexo novamente: ")


# --- VALIDAÇÃO DO ESTADO CIVIL ---
estado_civil = input("Digite seu estado civil ('s', 'c', 'v', 'd'): ")
while estado_civil != "s" and estado_civil != "c" and estado_civil != "v" and estado_civil != "d":
    print("Erro! Digite apenas 's', 'c', 'v' ou 'd'.")
    estado_civil = input("Digite seu estado civil novamente: ")


# --- EXIBIÇÃO DOS DADOS LOGO APÓS SEREM VALIDADOS ---
print("\n--- TODOS OS DADOS SÃO VÁLIDOS ---")
print("Nome:", nome)
print("Idade:", idade)
print("Salário:", salario)
print("Sexo:", sexo)
print("Estado Civil:", estado_civil)