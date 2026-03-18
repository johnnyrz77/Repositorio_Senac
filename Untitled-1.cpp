import sys
import time
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton 
from PyQt5.QtCore import Qt, QTimer, QRect
from PyQt5.QtGui import QPixmap

class MinhaJanela : public QMainWindow
{
    Q_OBJECT

public:
    MinhaJanela(QWidget *parent = nullptr) : QMainWindow(parent)
    {
        setWindowTitle("Joguinho C++");
        setGeometry(600, 300, 600, 300);
        setFocusPolicy(Qt::StrongFocus);

        velocidade = 5;
        gravidade = 1.2;
        forca_pulo = 18;
        vel_y = 0;
        no_chao = false;

        dash_vel = 12;
        dash_dur = 8;
        dash_timer = 0;
        em_dash = false;
        cooldown_dash = 30;
        cooldown_atual = 0;

        tempo_double_tap = 250;

        personagem = new QLabel(this);
        personagem->setGeometry(25, 25, 32, 32);
        personagem->setStyleSheet("background-color:red;");

        chao = new QLabel(this);
        chao->setGeometry(0, 255, 1000, 30);
        chao->setStyleSheet("background-color:gray;");

        parede1 = new QLabel(this);
        parede1->setGeometry(1100, 150, 100, 30);
        parede1->setStyleSheet("background-color:blue;");

        parede2 = new QLabel(this);
        parede2->setGeometry(1250, 90, 100, 30);
        parede2->setStyleSheet("background-color:yellow;");

        timer = new QTimer(this);
        connect(timer, &QTimer::timeout, this, &MinhaJanela::atualizar);
        timer->start(16);
    }

protected:
    void keyPressEvent(QKeyEvent *event) override
    {
        qint64 agora = QDateTime::currentMSecsSinceEpoch();

        if (event->key() == Qt::Key_A)
        {
            andando_esq = true;

            if (agora - ultima_A < tempo_double_tap && !em_dash && cooldown_atual == 0)
            {
                em_dash = true;
                dash_timer = dash_dur;
                direcao_dash = -1;
            }

            ultima_A = agora;
        }

        if (event->key() == Qt::Key_D)
        {
            andando_dir = true;

            if (agora - ultima_D < tempo_double_tap && !em_dash && cooldown_atual == 0)
            {
                em_dash = true;
                dash_timer = dash_dur;
                direcao_dash = 1;
            }

            ultima_D = agora;
        }

        if (event->key() == Qt::Key_W && no_chao)
        {
            vel_y = -forca_pulo;
            no_chao = false;
        }
    }

    void keyReleaseEvent(QKeyEvent *event) override
    {
        if (event->key() == Qt::Key_A)
            andando_esq = false;

        if (event->key() == Qt::Key_D)
            andando_dir = false;
    }

private:
    QLabel *personagem;
    QLabel *chao;
    QLabel *parede1;
    QLabel *parede2;
    QTimer *timer;

    float vel_y;
    float gravidade;
    float forca_pulo;
    int velocidade;
    bool no_chao;

    bool andando_esq = false;
    bool andando_dir = false;

    int dash_vel;
    int dash_dur;
    int dash_timer;
    bool em_dash;
    int direcao_dash;
    int cooldown_dash;
    int cooldown_atual;

    qint64 ultima_A = 0;
    qint64 ultima_D = 0;
    int tempo_double_tap;

    bool colide(int x, int y)
    {
        QRect futuro(x, y, 32, 32);
        return futuro.intersects(parede1->geometry()) ||
               futuro.intersects(parede2->geometry());
    }

    void atualizar()
    {
        int x = personagem->x();
        int y = personagem->y();

        vel_y += gravidade;
        int novo_y = y + vel_y;

        QRect futuroY(x, novo_y, 32, 32);

        if (futuroY.intersects(chao->geometry()) && vel_y > 0)
        {
            y = chao->y() - 32;
            vel_y = 0;
            no_chao = true;
        }
        else
        {
            y = novo_y;
            no_chao = false;
        }

        if (em_dash)
        {
            int novo_x = x + dash_vel * direcao_dash;
            if (!colide(novo_x, y))
                x = novo_x;

            dash_timer--;
            if (dash_timer <= 0)
            {
                em_dash = false;
                cooldown_atual = cooldown_dash;
            }
        }
        else
        {
            if (andando_esq && !colide(x - velocidade, y))
                x -= velocidade;

            if (andando_dir && !colide(x + velocidade, y))
                x += velocidade;
        }

        if (cooldown_atual > 0)
            cooldown_atual--;

        personagem->move(x, y);
    }
};

int main(int argc, char *argv[])
{
    QApplication a(argc, argv);
    MinhaJanela w;
    w.show();
    return a.exec();
}

#include "main.moc"