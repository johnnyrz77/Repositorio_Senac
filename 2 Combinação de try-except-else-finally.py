try:
    arquivo = open("teste.txt", "r")
    print(arquivo.read())
except FileNotFoundError:
    print("O arquivo nao foi encontrado")
else:
    print(arquivo.read)
finally:
    ("Fim da tentativa de acesso ao arquivo")