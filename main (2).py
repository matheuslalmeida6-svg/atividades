# criando as coleções contatos e numeros
contatos = []
numeros = []

# criando variável de controle
i = 0

# criando estrutura de repetição que popula a coleção
while(i < 3):
    nome = input("Digite o nome do contato: ")
    contatos.append(nome)
   
    numero = input("Digite o número do contato: ")
    numeros.append(numero)
   
    i = i + 1

# impressão da lista de contatos
j = len(contatos)
i = 0

print("--- Lista de Contatos --- ")

while(i < j):
    print("Contato: " + contatos[i] + " - Número: " + numeros[i])
    i = i + 1