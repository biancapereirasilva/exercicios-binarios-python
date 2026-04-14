cpf = int(input("Digite um CPF (somente dígitos): "))

#26790651843 => 267.906.518-43

dc = cpf % 100
cpf = cpf // 100

parte3 = cpf % 1000
cpf = cpf // 1000

parte2 = cpf % 1000
cpf = cpf // 1000

print(f"{cpf}.{parte2:03d}.{parte3:03d}-{dc:02d}")



