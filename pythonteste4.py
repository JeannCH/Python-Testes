mediaTotal = 0
mediaMaior = 0
mediaMenor = 10
alunoMenor = ""
alunoMaior = ""


for i in range(2):
  nome = input(f"\nNome do aluno  {i + 1}:" )
  n1 = float(input("Primeira nota: "))
  n2 = float(input("Segunda nota: "))
  media = (n1 + n2) / 2

#---

  if media < 6:
    situacao = "Reprovado"
    conceito = "Insuficiente"
  else:
      situacao = "Aprovado"
      if media < 8:
          conceito = "Regular"
      elif media < 9:
          conceito = "Bom"
      else:
          conceito = "Excelente"

#---

  if media > mediaMaior:
      mediaMaior = media
      alunoMaior = nome

  if media < mediaMenor:
      mediaMenor = media
      alunoMenor = nome

#---

  print(f"{nome} ficou com média: {media:.2f}")
  print(f"Portanto ficou {situacao} com conceito {conceito}") 

#---

  mediaTotal += media

mediaTurma = mediaTotal / 2 

print(f"\nMédia da Turma: {mediaTurma:.2f}")
print(f"Aluno com maior média é: {alunoMaior} ({mediaMaior:.2f})")
print(f"Aluno com menor média é: {alunoMenor} ({mediaMenor:.2f})")