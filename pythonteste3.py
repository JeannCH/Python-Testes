
nome = input("Nome do aluno: ")
n1 = float(input("Primeira nota: "))
n2 = float(input("Segunda nota: "))
media = (n1 + n2) / 2

#---
situacao = "Aprovado"

if (media < 6):
    situacao = "Reprovado"
    conceito = "Insuficiente"
elif (media < 8):
    conceito = "Regular"
elif (media < 9):
    conceito = "Bom"
else:
    conceito = "Excelente"

#---

print(f"{nome} ficou com média: {media:.2f}")
print(f"Portanto ficou {situacao} com conceito {conceito}")
