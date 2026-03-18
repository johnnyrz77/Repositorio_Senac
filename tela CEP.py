import requests
import sys
import webbrowser
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QMessageBox
from PyQt5.QtCore import QUrl

def limpaCampos():

    caixaTextoCEP.clear()
    caixaTextoRua.clear()
    caixaTextoBairro.clear()
    caixaTextoCidade.clear()
    caixaTextoUF.clear()
    caixaTextoCEP.setFocus()
    

def validaCampo():

    codigoCEP = caixaTextoCEP.text()

    if codigoCEP == "":
        QMessageBox.critical(telaCadastro, "ATENÇÃO ", "CEP PRECISA SER INFORMADO, VERIFIQUE. ")
        caixaTextoCEP.setFocus()
    else:

        tratarCEP(codigoCEP)

def tratarCEP(codigoCEP):
    codigoCEP = codigoCEP.replace("-", "")
    url = f"https://viacep.com.br/ws/{codigoCEP}/json/"

    try:

        response = requests.get(url)

        if response.status_code == 200:
            dados = response.json()

            if dados.get("erro"):
                QMessageBox.critical(telaCadastro, "Deu ruim", "CEP Não encontrado na base dados do VIACEP. ")
            else:
                caixaTextoRua.setText(dados.get('logradouro', ''))
                caixaTextoBairro.setText(dados.get('bairro', ''))
                caixaTextoCidade.setText(dados.get('localidade', ''))
                caixaTextoUF.setText(dados.get('uf', ''))

                QMessageBox.information(telaCadastro, "Consulta de CEP", "Endereço encontrado, parabéns amiguinho kskksks.  ")
        else:
            QMessageBox.critical(telaCadastro, "Deu ruim", f"Erro na requisição. Código de status: {response.status_code}" )

    except Exception as e:
        QMessageBox.critical(telaCadastro, "Erro", f"Ocorreu um exceção: {str(e)}")

app = QApplication(sys.argv)

def mostraMapa():
    rua = caixaTextoRua.text()
    cidade = caixaTextoCidade.text()
    uf = caixaTextoUF.text()

    if rua and cidade and uf:
        endereco = f"{rua}, {cidade} - {uf}"
        url = f"https://www.google.com/maps/search/?api=1&query={endereco}"
        mapa.load(QUrl(url))

telaCadastro = QWidget()
telaCadastro.setWindowTitle("Verificação de CEP com API ")
telaCadastro.setGeometry(100, 120, 900, 900)

mapa =  QWebEngineView(telaCadastro)
mapa.setGeometry(10, 175, 880, 400)

textoRotuloCEP = QLabel('CEP: ', telaCadastro)
textoRotuloCEP.move(10, 10)

textoRotulorRua = QLabel('Rua: ', telaCadastro)
textoRotulorRua.move(100,10)

textoRotulorBairro = QLabel('Bairro: ', telaCadastro)
textoRotulorBairro.move(10,60)

textoRotulorCidade = QLabel('Cidade: ', telaCadastro)
textoRotulorCidade.move(270,60)

textoRotulorUF = QLabel('UF: ', telaCadastro)
textoRotulorUF.move(530,60)

caixaTextoCEP = QLineEdit(telaCadastro)

caixaTextoCEP.setFixedWidth(80)

caixaTextoCEP.setInputMask("00000-000")
caixaTextoCEP.move(10,30)

caixaTextoRua = QLineEdit(telaCadastro)
caixaTextoRua.setFixedWidth(260)
caixaTextoRua.move(100,30)
caixaTextoRua.setEnabled(False)

caixaTextoBairro = QLineEdit(telaCadastro)
caixaTextoBairro.setFixedWidth(250)
caixaTextoBairro.move(10,80)
caixaTextoBairro.setEnabled(False)

caixaTextoCidade = QLineEdit(telaCadastro)
caixaTextoCidade.setFixedWidth(250)
caixaTextoCidade.move(270,80)
caixaTextoCidade.setEnabled(False)

caixaTextoUF = QLineEdit(telaCadastro)
caixaTextoUF.setFixedWidth(30)
caixaTextoUF.move(530,80)
caixaTextoUF.setEnabled(False)

botaoMapa = QPushButton('Abrir no mapa ', telaCadastro)
botaoMapa.move(485,115)
botaoMapa.clicked.connect(mostraMapa)

botaoBuscarCEP = QPushButton('Buscar CEP', telaCadastro)
botaoBuscarCEP.move(335,115)

botaoBuscarCEP.clicked.connect(validaCampo)

botaoLimpar = QPushButton('Limpar busca', telaCadastro)
botaoLimpar.move(410,115)

botaoLimpar.clicked.connect(limpaCampos)

telaCadastro.show()

sys.exit(app.exec_())

