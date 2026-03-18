import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtCore import Qt, QTimer, QRect

class MinhhaJanela(QMainWindow):
    def __init__(self):
        super().__init__()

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

        self.setWindowTitle("Joguinho")
        self.setGeometry(600, 300, 600, 300)
        self.setFocusPolicy(Qt.StrongFocus)

        self.personagem = QLabel(self)
        self.personagem.setGeometry(25, 25, 32, 32)
        self.personagem.setStyleSheet("background:red;")

        self.parede = QLabel(self)  # chão
        self.parede.setGeometry(0, 160, 600, 30)
        self.parede.setStyleSheet("background:gray;")

        self.parede2 = QLabel(self)  # parede azul
        self.parede2.setGeometry(240, 80, 30, 80)
        self.parede2.setStyleSheet("background:blue;")

        self.limite_camera = self.width() // 2

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.atualizar)
        self.timer.start(16)

    def keyPressEvent(self, e):
        if e.key() == Qt.Key_A:
            self.andando_esq = True
        elif e.key() == Qt.Key_D:
            self.andando_dir = True
        elif e.key() == Qt.Key_W and self.no_chao:
            self.vel_y = -self.forca_pulo
            self.no_chao = False
        elif e.key() == Qt.Key_Shift and not self.em_dash and self.cooldown_atual == 0:
            self.em_dash = True
            self.dash_timer = self.dash_dur

    def keyReleaseEvent(self, e):
        if e.key() == Qt.Key_A:
            self.andando_esq = False
        elif e.key() == Qt.Key_D:
            self.andando_dir = False

    def atualizar(self):
        x = self.personagem.x()
        y = self.personagem.y()

        self.vel_y += self.gravidade
        y += self.vel_y

        if self.em_dash:
            x += self.dash_vel
            self.dash_timer -= 1
            if self.dash_timer <= 0:
                self.em_dash = False
                self.cooldown_atual = self.cooldown_dash
        else:
            if self.andando_esq and not self.colide(x - self.velocidade, y):
                x -= self.velocidade
            if self.andando_dir and not self.colide(x + self.velocidade, y):
                x += self.velocidade

        if QRect(x, y, 32, 32).intersects(self.parede.geometry()) and self.vel_y > 0:
            y = self.parede.y() - 32
            self.vel_y = 0
            self.no_chao = True

        x = max(0, min(x, self.width() - 32))
        y = min(y, self.height() - 32)

        self.personagem.move(int(x), int(y))

        if self.cooldown_atual > 0:
            self.cooldown_atual -= 1

        self.camera()

    def colide(self, x, y):
        futuro = QRect(x, y, 32, 32)
        return futuro.intersects(self.parede2.geometry())

    def camera(self):
        px = self.personagem.x()
        if px > self.limite_camera:
            dx = px - self.limite_camera
            self.personagem.move(self.limite_camera, self.personagem.y())
            self.parede.move(self.parede.x() - dx, self.parede.y())
            self.parede2.move(self.parede2.x() - dx, self.parede2.y())


app = QApplication(sys.argv)
j = MinhhaJanela()
j.show()
sys.exit(app.exec_())