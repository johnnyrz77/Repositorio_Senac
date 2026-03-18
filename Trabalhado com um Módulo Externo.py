import requests

url = "https://api.github.com"

resposta = requests.get(url)

print("codigo de status:", resposta.status_code)

if resposta.status_code == 200:
    print("requisicao bem-sucecidade!\n")

    dados = resposta.json()

    print("Conteudo da resposta:")
    print(dados)
else:
    print("Erro !!!")