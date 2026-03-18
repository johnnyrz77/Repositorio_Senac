import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QLineEdit, QMessageBox

def limpaCampos():
    caixaTextoUsuario.clear()
    caixaTextoUsuario.setFocus()
    caixaTextolog.clear()
    caixaTextolog.setFocus()

app = QApplication(sys.argv)

telacadastro = QWidget()
telacadastro.setWindowTitle("Login")
telacadastro.setGeometry(100, 100, 320, 520)

textoRotuloUsuario = QLabel('Nome completo:', telacadastro)
textoRotuloUsuario.move(15, 30)

caixaTextoUsuario = QLineEdit(telacadastro)
caixaTextoUsuario.move(115, 30)

textoRotulolog = QLabel("Logradura: ", telacadastro)
textoRotulolog.move(15, 100)

caixaTextolog = QLineEdit(telacadastro)
caixaTextolog.move(115, 100)

textoRotuloCPF = QLabel("CPF: ", telacadastro)
textoRotuloCPF.move(15, 65)

caixaTextolCPF = QLineEdit(telacadastro)
caixaTextolCPF.move(115, 65)

textoRotuloNum = QLabel("Numero: ", telacadastro)
textoRotuloNum.move (15, 135)

caixaTextolNum = QLineEdit(telacadastro)
caixaTextolNum.move (115, 135)

textoRotuloComp = QLabel("Complemento: " , telacadastro)
textoRotuloComp.move (15, 170)

caixaTextolComp = QLineEdit(telacadastro)
caixaTextolComp.move (115, 170)

textoRotuloBairro = QLabel("Bairro: " , telacadastro)
textoRotuloBairro.move (15, 205)

caixaTextolBairro = QLineEdit(telacadastro)
caixaTextolBairro.move (115, 205)

textoRotuloCid = QLabel("Cidade: " , telacadastro)
textoRotuloCid.move (15, 240)

caixaTextolCid = QLineEdit(telacadastro)
caixaTextolCid.move (115, 240)

textoRotuloUF = QLabel("UF: " , telacadastro)
textoRotuloUF.move (15, 275)

caixaTextolUF = QLineEdit(telacadastro)
caixaTextolUF.move (115, 275)

textoRotuloData = QLabel("Data de nascimento: " , telacadastro)
textoRotuloData.move (15, 310)

caixaTextolData = QLineEdit(telacadastro)
caixaTextolData.move (115, 310)

textoRotuloNomeM = QLabel("Nome da Mãe: " , telacadastro)
textoRotuloNomeM.move (15, 345)

caixaTextolNomeM = QLineEdit(telacadastro)
caixaTextolNomeM.move (115, 345)

textoRotuloComp = QLabel("RG: " , telacadastro)
textoRotuloComp.move (15, 380)

caixaTextolComp = QLineEdit(telacadastro)
caixaTextolComp.move (115, 380)

botao = QPushButton('Cadastrar', telacadastro)
botao.move(100, 450)


telacadastro.show()
sys.exit(app.exec_())
