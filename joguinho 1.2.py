import sys
import time
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtCore import Qt, QTimer, QRect
 
class MinhhaJanela (QMainWindow):
    def __init__(self):
       super().__init__()

       self.ultimo_A = 0
       self.ultimo_D = 0
       self.tempo_double_tap = 0.25
       self.direcao_dash = 0

       self.velocidade = 5
       self.gravidade = 1.2
       self.forca_pulo = 18

       self.dash_vel = 18
       self.dash_dur = 8
       self.dash_timer = 0
       self.em_dash = False
       self.cooldown_dash = 30
       self.cooldown_atual = 0

       self.vel_y = 0
       self.no_chao = False
       self.andando_esq = False
       self.andando_dir = False

       self.setWindowTitle("joguinho")
       self.setGeometry(600, 300, 600, 300)
       self.setFocusPolicy(Qt.StrongFocus)

       self.personagem = QLabel(self)
       self.personagem.setGeometry(25, 25, 32, 32)
       self.personagem.setStyleSheet("background-color:red;")

       self.chao = QLabel(self)
       self.chao.setGeometry( 0, 230, 600, 30)
       self.chao.setStyleSheet("background-color:gray;")

       self.parede = QLabel(self)
       self.parede.setGeometry(240, 150, 30, 80)
       self.parede.setStyleSheet("background-color:blue;")
    
       self.limite_camera = self.width() // 2

       self.timer = QTimer(self)
       self.timer.timeout.connect(self.atualizar)
       self.timer.start(16)
    
    def keyPressEvent(self, event):
        agora = time.time()

        if event.key() == Qt.Key_A:
            self.andando_esq = True

            if agora - self.ultimo_A < self.tempo_double_tap and not self.em_dash and self.cooldown_atual == 0:
                self.em_dash = True
                self.dash_timer = self.dash_dur
                self.direcao_dash = -1

            self.ultimo_A = agora

        elif event.key() == Qt.Key_D:
            self.andando_dir = True

            if agora - self.ultimo_D < self.tempo_double_tap and not self.em_dash and self.cooldown_atual == 0:
                self.em_dash = True
                self.dash_timer = self.dash_dur
                self.direcao_dash = 1

            self.ultimo_D = agora

        elif event.key() == Qt.Key_W and self.no_chao:
            self.vel_y = -self.forca_pulo
            self.no_chao = False

    def atualizar(self):
        x = self.personagem.x()
        y = self.personagem.y()

        self.vel_y += self.gravidade
        novo_y = y + self.vel_y

        if QRect(int(x), int(novo_y), 32, 32).intersects(self.chao.geometry()) and self.vel_y > 0:
            y = self.chao.y() - 32
            self.vel_y = 0
            self.no_chao = True
        else:

            if QRect(int(x), int(novo_y), 32, 32).intersects(self.parede.geometry()) and self.vel_y > 0:
                y = self.parede.y() - 32
                self.vel_y = 0
            else:
                y = novo_y
                self.no_chao = False

        if self.em_dash:
            x += self.dash_vel * self.direcao_dash
            self.dash_timer -= 1

            if self.dash_timer <= 0:
                self.em_dash = False
                self.cooldown_atual = self.cooldown_dash
            
        else:
            if self.andando_esq:
                novo_x = x - self.velocidade
                if not self.colide(novo_x, y):
                    x = novo_x

            if self.andando_dir:
                novo_x = x + self.velocidade
                if not self.colide(novo_x, y):
                    x = novo_x

        if QRect(int (x), int(y), 32, 32).intersects(self.chao.geometry()) and self.vel_y > 0:
            y = self.chao.y() - 32
            self.vel_y = 0
            self.no_chao = True

        x = max(0, min(x, self.width() - 32))
        y = min(y, self.height() - 32)

        self.personagem.move(int(x), int(y))

        if self.cooldown_atual > 0:
            self.cooldown_atual -= 1

        self.camera()

    def colide(self, x, y):
        futuro = QRect(int(x), int(y), 32, 32)
        return futuro.intersects(self.parede.geometry())

    def camera(self):
        px = self.personagem.x()
        if px > self.limite_camera:
            dx = px - self.limite_camera
            self.personagem.move(self.limite_camera, self.personagem.y())
            self.chao.move(self.chao.x() - dx, self.chao.y())
            self.parede.move(self.parede.x() - dx, self.parede.y())        


app = QApplication(sys.argv)
j = MinhhaJanela()
j.show()
sys.exit(app.exec_())
