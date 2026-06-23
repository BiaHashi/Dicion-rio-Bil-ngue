dicionario = (
    ("Door", "porta", ), ("Apple", "marçã",), ("Cat", "Gato",), ("Book", "Livro",), ("Horse", "Cavalo",),
    )

print("Dicionário Bilíngue:")
for palavra in dicionario:
    print(f"{palavra[1]} = {palavra[0]}")

palavra_usuario = input("Digite uma palavra em inglês: ")

traduzir = [ingles for portugues, ingles in dicionario if portugues == palavra_usuario]

if traduzir:
    print(f"Tradução da palavra {palavra_usuario} é {traduzir[0]}")

else:
    print("Palavra não encontrada.")