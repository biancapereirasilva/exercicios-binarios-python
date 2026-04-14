binario = int(input("Binário:"))

soma = 0
pot2 = 1
while binario != 0:
    digito = binario % 10
    soma = soma + digito * pot2

    binario = binario // 10
    pot2 = pot2 * 10

    print(f"a representação decimal do número é {soma}")


