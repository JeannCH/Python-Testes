i = 1

while True:
    nome = (input(f"Nome da {i}° pessoa :"))
    anoNasc = int(input("Ano de Nascimento: "))
    idade = 2025 - anoNasc
    print (f"{nome} nasceu no ano de {anoNasc}. Portanto possui {idade} anos")

    continua = input ("\nDeseja continuar (S / N)? "). upper()
    if continua == ["S","SIM"]:
        i += 1
        continue
    else:
        break
print ("FIM DO PROGRAMA")