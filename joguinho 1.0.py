import sys
import time
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtCore import Qt, QTimer, QRect


# =========================
# PLAYER
# =========================
class Player(QLabel):
    def __init__(self, parent):
        super().__init__(parent)
        self.setGeometry(50, 50, 32, 32)
        self.setStyleSheet("background-color:red;")

        self.vel_y = 0
        self.velocidade = 5
        self.gravidade = 1.2
        self.forca_pulo = 18
        self.no_chao = False

        self.vida = 100
        self.invencivel = 0

        self.andando_esq = False
        self.andando_dir = False

    def aplicar_gravidade(self):
        self.vel_y += self.gravidade
        self.move(self.x(), int(self.y() + self.vel_y))

    def mover_horizontal(self):
        if self.andando_esq:
            self.move(self.x() - self.velocidade, self.y())
        if self.andando_dir:
            self.move(self.x() + self.velocidade, self.y())

    def pular(self):
        if self.no_chao:
            self.vel_y = -self.forca_pulo
            self.no_chao = False

    def receber_dano(self, dano):
        if self.invencivel == 0:
            self.vida -= dano
            self.invencivel = 30

    def atualizar_invencibilidade(self):
        if self.invencivel > 0:
            self.invencivel -= 1


# =========================
# INIMIGO
# =========================
class Enemy(QLabel):
    def __init__(self, parent, x, y):
        super().__init__(parent)
        self.setGeometry(x, y, 32, 32)
        self.setStyleSheet("background-color:green;")

        self.vel = 2
        self.dir = 1
        self.limite_esq = x - 100
        self.limite_dir = x + 100

    def patrulhar(self):
        novo_x = self.x() + self.vel * self.dir

        if novo_x < self.limite_esq or novo_x > self.limite_dir:
            self.dir *= -1

        self.move(self.x() + self.vel * self.dir, self.y())


# =========================
# JOGO PRINCIPAL
# =========================
class Game(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Jogo 2.0")
        self.setGeometry(600, 300, 800, 400)
        self.setFocusPolicy(Qt.StrongFocus)

        self.player = Player(self)

        self.chao = QLabel(self)
        self.chao.setGeometry(0, 350, 2000, 50)
        self.chao.setStyleSheet("background-color:gray;")

        # Lista de inimigos
        self.inimigos = []
        for i in range(3):
            inimigo = Enemy(self, 300 + i * 200, 318)
            self.inimigos.append(inimigo)

        # HUD Vida
        self.label_vida = QLabel(self)
        self.label_vida.setGeometry(10, 10, 200, 20)
        self.label_vida.setStyleSheet("color:white;")
        self.label_vida.setText("Vida: 100")

        # Timer
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.atualizar)
        self.timer.start(16)

    # =========================
    # CONTROLES
    # =========================
    def keyPressEvent(self, event):
        if event.key() == Qt.Key_A:
            self.player.andando_esq = True

        if event.key() == Qt.Key_D:
            self.player.andando_dir = True

        if event.key() == Qt.Key_W:
            self.player.pular()

    def keyReleaseEvent(self, event):
        if event.key() == Qt.Key_A:
            self.player.andando_esq = False

        if event.key() == Qt.Key_D:
            self.player.andando_dir = False

    # =========================
    # ATUALIZAÇÃO PRINCIPAL
    # =========================
    def atualizar(self):

        # Gravidade
        self.player.aplicar_gravidade()

        # Movimento
        self.player.mover_horizontal()

        # Colisão com chão
        if self.player.geometry().intersects(self.chao.geometry()):
            self.player.move(self.player.x(), self.chao.y() - 32)
            self.player.vel_y = 0
            self.player.no_chao = True

        # Inimigos
        for inimigo in self.inimigos:
            inimigo.patrulhar()

            if self.player.geometry().intersects(inimigo.geometry()):
                self.player.receber_dano(1)

        # Atualizar invencibilidade
        self.player.atualizar_invencibilidade()

        # Atualizar HUD
        self.label_vida.setText(f"Vida: {self.player.vida}")

        # Game Over
        if self.player.vida <= 0:
            self.label_vida.setText("GAME OVER")
            self.timer.stop()


# =========================
# EXECUÇÃO
# =========================
app = QApplication(sys.argv)
game = Game()
game.show()
sys.exit(app.exec_())