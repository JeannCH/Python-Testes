
nome = input("Nome do aluno: ")

n1 = float(input("Primeira nota: "))

n2 = float(input("Segunda nota: "))

media = (n1 + n2) / 2

print (f"{nome} ficou com média: {media:.2f}")

print ("  SITUAÇÃO: " + ("Reprovado" if media < 6 else "Aprovado"))

print ("  CONCEITO: " + ("Insuficiente" if media < 6 else "Regular" if media < 8 else "Bom" if media < 9 else "Excelente"))

