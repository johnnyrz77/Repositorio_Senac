import os

diretorio_atual = os.getcwd()
print("Diretório atual:", diretorio_atual)

conteudos = os.listdir(diretorio_atual)
print("\nConteudos do diretorio:")
for item in conteudos:
    print(item)

novo_dir = "novo_diretorio"

if not os.path.exists(novo_dir):
    os.mkdir(novo_dir)
    print("\nDiretorio criado:" , novo_dir)
else:
    print("\nO diretorio ja existe")

if os.path.exists(novo_dir):
    print("SUCESSO")
else:
    print("ERRO")