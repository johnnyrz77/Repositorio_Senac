import csv

with open('alunos.csv', 'w', newline='') as arquivo:
    nome = input("Digite o nome do aluno: "),
    idade = input("Digite  a idade do aluno: "),
    nota = input("Digite a nota do aluno: ")
    escritor = csv.writer(arquivo)
    escritor.writerows(dados)

    dados = [
    ['nome', 'idade', 'nota'],
    [nome, idade, nota]
]
    with open('alunos.csv', 'r') as arquivo:
        leitor = csv.reader(arquivo)
        for linha in leitor:
            print(linha)