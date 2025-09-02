total_media = 0  
maior_media = 0
menor_media = 10
nome_maior = ""
nome_menor = ""

for i in range(2): 
    nome = input(f"\nNome do aluno {i + 1}: ")
    n1 = float(input("Primeira nota: "))
    n2 = float(input("Segunda nota: "))
    media = (n1 + n2) / 2

    if media < 6:
        situacao = "Aluno reprovado"
        conceito = "Insuficiente"
    else:
        situacao = "Aluno aprovado"
        if media < 8:
            conceito = "Regular"
        elif media < 9:
            conceito = "Bom"
        else:
            conceito = "Excelente"
    
    if media > maior_media:
        maior_media = media
        nome_maior = nome
    if media < menor_media:
        menor_media = media
        nome_menor = nome

    print(f"{nome} ficou com média: {media:.2f}")
    print(f"Portanto, {situacao} com conceito {conceito}")

    total_media += media 

media_turma = total_media / 2

print(f"\nMédia da turma: {media_turma:.2f}")
print(f"A maior média: {nome_maior} ({maior_media:.2f})")
print(f"A menor média: {nome_menor} ({menor_media:.2f})")
