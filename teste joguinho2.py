import sys
import time
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtCore import Qt, QTimer, QRect


class MinhhaJanela(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("joguinho")
        self.setGeometry(600, 300, 600, 300)
        self.setFocusPolicy(Qt.StrongFocus)

        # movimento
        self.vel_x = 0
        self.vel_y = 0
        self.velocidade = 5

        # gravidade estilo celeste
        self.gravidade_subindo = 0.6
        self.gravidade_caindo = 1.4
        self.gravidade_wall = 0.3

        self.forca_pulo = 18

        self.no_chao = False

        self.andando_esq = False
        self.andando_dir = False

        # parede
        self.na_parede = False
        self.direcao_parede = 0

        # coyote time
        self.coyote_time = 6
        self.coyote_timer = 0

        # jump buffer
        self.jump_buffer = 6
        self.jump_timer = 0

        # dash
        self.ultima_A = 0
        self.ultima_D = 0
        self.tempo_double_tap = 0.25

        self.em_dash = False
        self.dash_vel = 15
        self.dash_timer = 0
        self.dash_dur = 6
        self.direcao_dash = 0

        # timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.atualizar)
        self.timer.start(16)

        # personagem
        self.personagem = QLabel(self)
        self.personagem.setGeometry(50, 50, 32, 32)
        self.personagem.setStyleSheet("background:red")

        # chão
        self.chao = QLabel(self)
        self.chao.setGeometry(0, 260, 1000, 30)
        self.chao.setStyleSheet("background:gray")

        # paredes
        self.parede = QLabel(self)
        self.parede.setGeometry(200, 100, 32, 200)
        self.parede.setStyleSheet("background:green")

        self.paredes = [self.parede]

    # teclas pressionadas
    def keyPressEvent(self, event):

        agora = time.time()

        if event.key() == Qt.Key_A:

            self.andando_esq = True

            if agora - self.ultima_A < self.tempo_double_tap:
                self.iniciar_dash(-1)

            self.ultima_A = agora

        if event.key() == Qt.Key_D:

            self.andando_dir = True

            if agora - self.ultima_D < self.tempo_double_tap:
                self.iniciar_dash(1)

            self.ultima_D = agora

        if event.key() == Qt.Key_W:
            self.jump_timer = self.jump_buffer

    def keyReleaseEvent(self, event):

        if event.key() == Qt.Key_A:
            self.andando_esq = False

        if event.key() == Qt.Key_D:
            self.andando_dir = False

    def iniciar_dash(self, direcao):

        if not self.em_dash:
            self.em_dash = True
            self.direcao_dash = direcao
            self.dash_timer = self.dash_dur

    def atualizar(self):

        x = self.personagem.x()
        y = self.personagem.y()

        # detectar parede
        self.na_parede = False

        if self.colide(x - 4, y):
            self.na_parede = True
            self.direcao_parede = -1

        elif self.colide(x + 4, y):
            self.na_parede = True
            self.direcao_parede = 1

        # coyote time
        if self.no_chao:
            self.coyote_timer = self.coyote_time
        else:
            self.coyote_timer -= 1

        # jump buffer
        if self.jump_timer > 0:
            self.jump_timer -= 1

        # pulo
        if self.jump_timer > 0 and (self.no_chao or self.coyote_timer > 0):

            self.vel_y = -self.forca_pulo
            self.jump_timer = 0
            self.no_chao = False

        # wall jump
        if self.jump_timer > 0 and self.na_parede:

            self.vel_y = -self.forca_pulo
            self.vel_x = 10 * -self.direcao_parede
            self.jump_timer = 0

        # gravidade
        if self.na_parede and self.vel_y > 0:

            self.vel_y += self.gravidade_wall

        elif self.vel_y < 0:

            self.vel_y += self.gravidade_subindo

        else:

            self.vel_y += self.gravidade_caindo

        # dash
        if self.em_dash:

            x += self.dash_vel * self.direcao_dash
            self.dash_timer -= 1

            if self.dash_timer <= 0:
                self.em_dash = False

        else:

            if self.andando_esq:
                x -= self.velocidade

            if self.andando_dir:
                x += self.velocidade

        # movimento vertical
        y += self.vel_y

        # colisão chão
        if QRect(int(x), int(y), 32, 32).intersects(self.chao.geometry()):

            y = self.chao.y() - 32
            self.vel_y = 0
            self.no_chao = True

        else:
            self.no_chao = False

        self.personagem.move(int(x), int(y))

    def colide(self, x, y):

        r = QRect(int(x), int(y), 32, 32)

        for parede in self.paredes:

            if r.intersects(parede.geometry()):
                return True

        return False


app = QApplication(sys.argv)

j = MinhhaJanela()
j.show()

sys.exit(app.exec_())