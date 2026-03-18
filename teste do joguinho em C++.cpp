#include <QApplication>
#include <QMainWindow>
#include <QLabel>
#include <QTimer>
#include <QKeyEvent>
#include <QRect>

class MinhaJanela : public QMainWindow
{
    Q_OBJECT

public:
    MinhaJanela(QWidget *parent = nullptr) : QMainWindow(parent)
    {
        velocidade = 5;
        gravidade = 1.2;
        forca_pulo = 18;

        dash_vel = 18;
        dash_dur = 8;
        dash_timer = 0;
        em_dash = false;
        cooldown_dash = 30;
        cooldown_atual = 0;

        vel_y = 0;
        no_chao = false;
        andando_esq = false;
        andando_dir = false;

        setWindowTitle("Joguinho");
        setGeometry(600, 300, 600, 300);
        setFocusPolicy(Qt::StrongFocus);

        personagem = new QLabel(this);
        personagem->setGeometry(25, 25, 32, 32);
        personagem->setStyleSheet("background-color:red;");

        chao = new QLabel(this);
        chao->setGeometry(0, 160, 600, 30);
        chao->setStyleSheet("background-color:gray;");

        parede = new QLabel(this);
        parede->setGeometry(240, 80, 30, 80);
        parede->setStyleSheet("background-color:blue;");

        limite_camera = width() / 2;

        timer = new QTimer(this);
        connect(timer, &QTimer::timeout, this, &MinhaJanela::atualizar);
        timer->start(16);
    }

protected:
    void keyPressEvent(QKeyEvent *event) override
    {
        if (event->key() == Qt::Key_A)
            andando_esq = true;

        else if (event->key() == Qt::Key_D)
            andando_dir = true;

        else if (event->key() == Qt::Key_W && no_chao)
        {
            vel_y = -forca_pulo;
            no_chao = false;
        }

        else if (event->key() == Qt::Key_Shift && !em_dash && cooldown_atual == 0)
        {
            em_dash = true;
            dash_timer = dash_dur;
        }
    }

    void keyReleaseEvent(QKeyEvent *event) override
    {
        if (event->key() == Qt::Key_A)
            andando_esq = false;

        else if (event->key() == Qt::Key_D)
            andando_dir = false;
    }

private:
    QLabel *personagem;
    QLabel *chao;
    QLabel *parede;
    QTimer *timer;

    int velocidade;
    double gravidade;
    int forca_pulo;

    int dash_vel;
    int dash_dur;
    int dash_timer;
    bool em_dash;
    int cooldown_dash;
    int cooldown_atual;

    double vel_y;
    bool no_chao;
    bool andando_esq;
    bool andando_dir;

    int limite_camera;

    bool colide(int x, int y)
    {
        QRect futuro(x, y, 32, 32);
        return futuro.intersects(parede->geometry());
    }

    void atualizar()
    {
        int x = personagem->x();
        int y = personagem->y();

        vel_y += gravidade;
        int novo_y = y + vel_y;

        QRect futuro(x, novo_y, 32, 32);

        if (futuro.intersects(chao->geometry()) && vel_y > 0)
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
            x += dash_vel;
            dash_timer--;

            if (dash_timer <= 0)
            {
                em_dash = false;
                cooldown_atual = cooldown_dash;
            }
        }
        else
        {
            if (andando_esq)
            {
                int novo_x = x - velocidade;
                if (!colide(novo_x, y))
                    x = novo_x;
            }

            if (andando_dir)
            {
                int novo_x = x + velocidade;
                if (!colide(novo_x, y))
                    x = novo_x;
            }
        }

        x = std::max(0, std::min(x, width() - 32));
        y = std::min(y, height() - 32);

        personagem->move(x, y);

        if (cooldown_atual > 0)
            cooldown_atual--;

        camera();
    }

    void camera()
    {
        int px = personagem->x();

        if (px > limite_camera)
        {
            int dx = px - limite_camera;

            personagem->move(limite_camera, personagem->y());
            chao->move(chao->x() - dx, chao->y());
            parede->move(parede->x() - dx, parede->y());
        }
    }
};

int main(int argc, char *argv[])
{
    QApplication a(argc, argv);
    MinhaJanela w;
    w.show();
    return a.exec();
}
