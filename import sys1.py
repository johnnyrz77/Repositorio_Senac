import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap

class MinhhaJanela (QMainWindow):
    def __init__(self):
       super().__init__()
    
       self.setWindowTitle("Minha Primeira Janela")
       self.setGeometry(500, 200, 600, 250)

        
       self.personagem = QLabel(self)
       self.personagem.setPixmap(QPixmap("personagem.png"))
       self.personagem.setGeometry(260, 140, 64, 64)

       self.velocidade = 10

        
       self.criar_botao("W", 250, 70)
       self.criar_botao("A", 140, 120)
       self.criar_botao("S", 250, 120)
       self.criar_botao("D", 360, 120)


       self.setFocusPolicy(Qt.StrongFocus)


    def criar_botao(self, texto, x, y):
        btn = QPushButton(texto, self)
        btn.setGeometry(x, y, 60, 40)
        btn.clicked.connect(lambda _, t=texto: self.mover(t))

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_W:
            self.acao("W")
        elif event.key () == Qt.Key_A:
            self.acao("A")
        elif event.key () == Qt.Key_S:
            self.acao("S")
        elif event.key () == Qt.Key_D:
            self.acao("D")



app = QApplication(sys.argv)
janela = MinhhaJanela()
janela.show()
sys.exit(app.exec_())
