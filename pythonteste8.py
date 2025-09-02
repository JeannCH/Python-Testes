
def func1(nota1, nota2):
	
	media = (nota1 + nota2) / 2
	return media

def func2(media, nome):
	
	print(f"O(A) {nome} teve a media de: {media:.2f}")

nome = input(f"\nNome do Aluno(a): ")
nota1 = float(input("Primeira Nota: "))
nota2 = float(input("Segunda Nota: "))

media = func1(nota1, nota2)
func2(media,nome)