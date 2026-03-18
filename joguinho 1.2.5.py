import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton 
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt, QTimer
 
class MinhhaJanela (QMainWindow):
    def __init__(self):
       super().__init__()

       self.andando_esquerda = False
       self.andando_direta = False

       self.vel_y = 0
       self.gravidade = 1.2
       self.forca_pulo = 18
       self.no_chao = False

       self.timer = QTimer(self)
       self.timer.timeout.connect(self.aplicar_gravidade)
       self.timer.start(16)
    
       self.setWindowTitle("Minha Primeira Janela")
       self.setGeometry(600, 300, 600, 300)

       self.camera_x = 0
       self.limite_camera = self.width() // 2
       
       pixamp = QPixmap("mario.png")
       pixamp = pixamp.scaled(64, 64, Qt.KeepAspectRatio, Qt.FastTransformation)

       self.personagem = QLabel(self)
       self.personagem.setGeometry(25, 25, 32, 32)
       self.personagem.setStyleSheet("background-color: red;")
       self.personagem.show()
       self.personagem.raise_()

       self.parede = QLabel(self)
       self.parede.setGeometry( 0, 160, 1000, 30)
       self.parede.setStyleSheet("background-color: gray;")
       self.parede.show()

       self.parede2 = QLabel(self)
       self.parede2.setGeometry(40, 120, 100, 30)
       self.parede2.setStyleSheet("background-color: blue;")
       self.parede2.show()

       self.velocidade = 5
 
       self.criar_botao("W", 460, 200)
       self.criar_botao("A", 390, 250)
       self.criar_botao("S", 460, 250)
       self.criar_botao("D", 530, 250)


       self.setFocusPolicy(Qt.StrongFocus)


    def criar_botao (self, texto, x, y):
        btn = QPushButton (texto, self)
        btn.setGeometry(x, y, 60, 40)
        btn.clicked.connect(lambda _, t=texto: self.mover(t))
    
    def keyPressEvent(self, event):
        if event.key() == Qt.Key_W:
            self.mover("W")
        elif event.key() == Qt.Key_A:
            self.mover("A")
        elif event.key() == Qt.Key_S:
            self.mover("S")
        elif event.key() == Qt.Key_D:
            self.mover("D")
    
    def aplicar_gravidade(self):

            self.vel_y += self.gravidade

            x = self.personagem.x()
            y = self.personagem.y() + self.vel_y

            if self.andando_esquerda:
                novo_x = x - self.velocidade
                if not self.colide_lateral(novo_x, self.personagem.y()):
                    x = novo_x
            
            if self.andando_direta:
                novo_x = x + self.velocidade
                if not self.colide_lateral(novo_x, self.personagem.y()):
                    x = novo_x

            x, y = self.limitar_tela(x, y)

            self.personagem.move(int(x), int(y))
            self.no_chao = False

            if( 
                self.personagem.geometry().intersects(self.parede.geometry())
                and self.vel_y >0
            ):
                self.personagem.move(
                    x,
                    self.parede.y() - self.personagem.height()
                )
                self.vel_y = 0
                self.no_chao = True

            if (
                self.personagem.geometry().intersects(self.parede2.geometry())
                and self.vel_y > 0
            ):
                self.personagem.move(
                    x,
                    self.parede2.y() -self.personagem.height()
                )
                self.vel_y = 0
                self.no_chao = True

                self.atualizar_camera()

    def mover(self, direcao):
        x = self.personagem.x()
        y = self.personagem.y()

        if direcao == "W":
            if self.no_chao:
                self.vel_y = -self.forca_pulo
                self.no_chao = False

        elif direcao  == "A":
            self.personagem.move(x - self.velocidade, y)

        elif direcao == "D":
            self.personagem.move(x + self.velocidade, y)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_W:
            if self.no_chao:
                self.vel_y = -self.forca_pulo
                self.no_chao = False

        elif event.key() == Qt.Key_A:
            self.andando_esquerda = True
        
        elif event.key() == Qt.Key_D:
            self.andando_direta = True

    def keyReleaseEvent(self, event):
        if event.key() == Qt.Key_A:
            self.andando_esquerda = False

        elif event.key() == Qt.Key_D:
            self.andando_direta = False

    def colide_lateral(self, novo_x, y):
        rect_personagem = self.personagem.geometry()
        rect_personagem.moveTo(novo_x, y)

        if rect_personagem.intersects(self.parede2.geometry()):
            return True

        return False

    def limitar_tela(self, x, y):
        max_x = self.width() - self.personagem.width()
        max_y = self.height() - self.personagem.height()

        x= max(0, min(x, max_x))
        y= max(0, min(y, max_y))

        return x, y

    def atualizar_camera(self):
        px = self.personagem.x()

        if px > self.limite_camera:
            deslocamento = px - self.limite_camera
            self.camera_x += deslocamento

            self.personagem.move(self.limite_camera, self.personagem.y())

            self.parede.move(self.parede.x() - deslocamento, self.parede.y())
            self.parede2.move(self.parede2.x() - deslocamento, self.parede2.y())        


app = QApplication(sys.argv)
janela = MinhhaJanela()
janela.show()
sys.exit(app.exec_())
