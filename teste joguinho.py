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

        self.vel_y = 0
        self.velocidade = 5

        self.gravidade = 1.4
        self.gravidade_wall = 0.2

        self.forca_pulo = 20
        self.forca_segundo_pulo = 14
        self.forca_wall_jump = 16

        self.pulos_max = 2
        self.pulos_restantes = 2

        self.no_chao = False

        self.andando_esq = False
        self.andando_dir = False

        self.na_parede = False
        self.direcao_parede = 0

        # memória da parede (tolerância)
        self.wall_jump_timer = 0
        self.wall_jump_tempo = 6

        self.ultima_A = 0
        self.ultima_D = 0
        self.tempo_double_tap = 0.25

        self.dash_vel = 20
        self.dash_dur = 10
        self.dash_timer = 0
        self.direcao_dash = 0
        self.em_dash = False

        self.dash_max = 1
        self.dash_restante = 1

        self.cooldown_dash = 25
        self.cooldown_atual = 0

        self.limite_camera = self.width() // 2

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.atualizar)
        self.timer.start(16)

        self.personagem = QLabel(self)
        self.personagem.setGeometry(25, 25, 32, 32)
        self.personagem.setStyleSheet("background:red")

        self.chao = QLabel(self)
        self.chao.setGeometry(0, 255, 1000, 30)
        self.chao.setStyleSheet("background:gray")

        self.parede1 = QLabel(self)
        self.parede1.setGeometry(1100, 180, 100, 30)
        self.parede1.setStyleSheet("background:blue")

        self.parede2 = QLabel(self)
        self.parede2.setGeometry(0, 35, 32, 220)
        self.parede2.setStyleSheet("background:blue")

        self.parede3 = QLabel(self)
        self.parede3.setGeometry(110, 35, 32, 220)
        self.parede3.setStyleSheet("background:green")

        self.paredes = [self.parede1, self.parede2, self.parede3]

    # ---------------- TECLADO ---------------- #

    def keyPressEvent(self, event):

        agora = time.time()

        if event.key() == Qt.Key_A:

            self.andando_esq = True

            if agora - self.ultima_A < self.tempo_double_tap and not self.em_dash and self.dash_restante > 0 and not self.no_chao:

                self.em_dash = True
                self.dash_timer = self.dash_dur
                self.direcao_dash = -1
                self.dash_restante -= 1

            self.ultima_A = agora

        elif event.key() == Qt.Key_D:

            self.andando_dir = True

            if agora - self.ultima_D < self.tempo_double_tap and not self.em_dash and self.dash_restante > 0 and not self.no_chao:

                self.em_dash = True
                self.dash_timer = self.dash_dur
                self.direcao_dash = 1
                self.dash_restante -= 1

            self.ultima_D = agora

        elif event.key() == Qt.Key_W:

            # WALL JUMP
            if (self.na_parede or self.wall_jump_timer > 0) and not self.no_chao:

                self.vel_y = -self.forca_wall_jump

                if self.direcao_parede == 1:
                    self.personagem.move(self.personagem.x() - 8, self.personagem.y())

                if self.direcao_parede == -1:
                    self.personagem.move(self.personagem.x() + 8, self.personagem.y())

                self.pulos_restantes = 1

            # PULO NORMAL OU DOUBLE JUMP
            elif self.pulos_restantes > 0:

                if self.pulos_restantes == 2:
                    self.vel_y = -self.forca_pulo
                else:
                    self.vel_y = -self.forca_segundo_pulo

                self.pulos_restantes -= 1
                self.no_chao = False

    def keyReleaseEvent(self, event):

        if event.key() == Qt.Key_A:
            self.andando_esq = False

        if event.key() == Qt.Key_D:
            self.andando_dir = False

    # ---------------- UPDATE ---------------- #

    def atualizar(self):

        x = self.personagem.x()
        y = self.personagem.y()

        self.na_parede = False

        if self.colide(x - 4, y):

            self.na_parede = True
            self.direcao_parede = -1

        elif self.colide(x + 4, y):

            self.na_parede = True
            self.direcao_parede = 1

        # memória da parede
        if self.na_parede:
            self.wall_jump_timer = self.wall_jump_tempo
        else:
            if self.wall_jump_timer > 0:
                self.wall_jump_timer -= 1

        if not self.em_dash:

            if self.na_parede and not self.no_chao and self.vel_y > 0:
                self.vel_y += self.gravidade_wall
            else:
                self.vel_y += self.gravidade

        novo_y = y + self.vel_y

        colidiu = False

        if QRect(int(x), int(novo_y), 32, 32).intersects(self.chao.geometry()) and self.vel_y > 0:

            y = self.chao.y() - 32
            self.vel_y = 0
            self.no_chao = True
            self.dash_restante = self.dash_max
            self.pulos_restantes = self.pulos_max
            colidiu = True

        for parede in self.paredes:

            if QRect(int(x), int(novo_y), 32, 32).intersects(parede.geometry()) and self.vel_y > 0:

                y = parede.y() - 32
                self.vel_y = 0
                self.no_chao = True
                self.dash_restante = self.dash_max
                self.pulos_restantes = self.pulos_max
                colidiu = True
                break

        if not colidiu:

            y = novo_y
            self.no_chao = False

        # DASH
        if self.em_dash:

            self.vel_y = 0

            novo_x = x + self.dash_vel * self.direcao_dash

            if not self.colide(novo_x, y):
                x = novo_x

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

        x = max(0, min(x, self.width() - 32))
        y = max(0, min(y, self.height() - 32))

        self.personagem.move(int(x), int(y))

        if self.cooldown_atual > 0:
            self.cooldown_atual -= 1

        self.camera()

    # ---------------- COLISÃO ---------------- #

    def colide(self, x, y):

        futuro = QRect(int(x), int(y), 32, 32)

        for parede in self.paredes:

            if futuro.intersects(parede.geometry()):
                return True

        return False

    # ---------------- CAMERA ---------------- #

    def camera(self):

        px = self.personagem.x()

        if px > self.limite_camera:

            dx = px - self.limite_camera

            self.personagem.move(self.limite_camera, self.personagem.y())

            self.chao.move(self.chao.x() - dx, self.chao.y())
            self.parede1.move(self.parede1.x() - dx, self.parede1.y())
            self.parede2.move(self.parede2.x() - dx, self.parede2.y())
            self.parede3.move(self.parede3.x() - dx, self.parede3.y())


app = QApplication(sys.argv)

j = MinhhaJanela()
j.show()

sys.exit(app.exec_())