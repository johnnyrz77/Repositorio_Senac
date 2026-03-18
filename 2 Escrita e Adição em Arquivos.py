with open('citações.txt', 'a' ) as arquivo:
    citacao = input("digite um citação:")
    arquivo.write(citacao)
    with open('citações.txt', 'r') as arquivo:
        conteudo = arquivo.read()
        print(conteudo)