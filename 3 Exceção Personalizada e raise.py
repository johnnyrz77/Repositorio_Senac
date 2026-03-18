def verificar_idade(idade):
    if idade < 0:
        raise ValueError("a idade nao pode ser negativa")
    elif idade > 150:
        raise ValueError("era pra voce ta morto")
    elif idade > 18:
        print("Maior de idade")
    else:
        print("menor de idade")

try:
    verificar_idade(160)
except ValueError as e:
    print(f"Erro: {e}")