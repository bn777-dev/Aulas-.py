sexo = str(input("Qual seu Sexo ? ")).strip().upper()[0]
while sexo not in "MmFf":
    sexo = str(input("Sexo inválido. Por favor, informe seu sexo novamente: ")).strip().upper()[0]

print("Sexo {} registrado com sucesso!".format(sexo))