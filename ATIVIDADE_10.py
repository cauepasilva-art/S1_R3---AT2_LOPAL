senha_correta = "676767"

senha_digitada = input("Digite a senha numérica para entrar: ")

while senha_digitada != senha_correta:

    print("Perdeu aura! Tente novamente.")

    senha_digitada = input("Digite a senha numérica para entrar: ")

print("Acesso liberado")