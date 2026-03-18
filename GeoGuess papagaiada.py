import sys
import os
import folium
import random
import math
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QWidget, QFrame, QLabel
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QObject, pyqtSlot, QUrl, QTimer
from PyQt5.QtWebChannel import QWebChannel

cidades = [
    (-22.9068, -43.1729),
    (-19.9167, -43.9345),
    (-25.4284, -49.2733),
    (-30.0346, -51.2177), 
    (-3.7319, -38.5267),      
    (-15.7939, -47.8828),   
    (-20.4697, -54.6201),        
    (-7.1153, -34.8610),      
    (-10.9472, -37.0731),   
    (-3.1190, -60.0217),    
    (-2.5307, -44.3068),       
    (-5.7945, -35.2110),    
    (-15.6010, -56.0979),    
    (-23.5339, -46.6253),       
    (-1.4550, -48.5039),
    (-22.9035, -47.0616),  
    (-21.7622, -43.3436),  
    (-23.9618, -46.3322),    
]

lat_secreta, lon_secreta = random.choice(cidades)
print("COORDENADA SECRETA ", lat_secreta, lon_secreta)

novo_mapa = None
navegador_global = None 
lat_palpite = None
lon_palpite = None

def mostrar_street_view():
    url = f"https://www.google.com/maps/@?api=1&map_action=pano&viewpoint={lat_secreta},{lon_secreta}"
    navegador_global.load(QUrl(url))

def mostrar_mapa(mapa_view):
    global nome_mapa
    mapa = folium.Map(
        location=[-14.2350, -51.9253],
        zoom_start=4,
        min_zoom=4,
        max_bounds=True
    )
    mapa.fit_bounds([[-33.75, -73.99], [5.27, -34.79]])
    nome_mapa = mapa.get_name()

    click_script = f"""
    <script src="qrc:///qtwebchannel/qwebchannel.js"></script>
    <script>
    var backend;
    var marker;

    new QWebChannel(qt.webChannelTransport, function(channel) {{
        backend = channel.objects.backend;

    {nome_mapa}.on('click', function(e) {{
    
        if (marker) {{
            {nome_mapa}.removeLayer(marker);
        }}
        marker = L.marker(e.latlng).addTo({nome_mapa});


        backend.receberCoordenadas(
            e.latlng.lat, 
            e.latlng.lng
        );
    }});
}});
</script>
"""

    mapa.get_root().html.add_child(folium.Element(click_script))
    mapa.save("mapa.html")
    caminho = os.path.abspath("mapa.html")
    mapa_view.load(QUrl.fromLocalFile(caminho))

def calcular_distancia(lat1, lon1, lat2, lon2):
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat/2)**2 +
        math.cos(math.radians(lat1)) *
        math.cos(math.radians(lat2)) *
        math.sin(dlon/2)**2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

def calcular_pontos(distancia):
    if distancia <= 50: return 5000
    elif distancia <= 200: return 4000
    elif distancia <= 500: return 3000
    elif distancia <= 1000: return 2000
    else: return 1000

def confirmar_palpite():
    global lat_palpite, lon_palpite

    if lat_palpite is None:
        print("faça um palpite primeiro")
        return
    
    distancia = calcular_distancia(
        lat_palpite, lon_palpite,
        lat_secreta, lon_secreta
    )

    pontos = calcular_pontos(distancia)

    print("Distancia: ", round(distancia, 2), "km")
    print("pontos: ", pontos)

    script = f"""
    var alvo = L.marker(
        [{lat_secreta}, {lon_secreta}],
        {{
            icon: L.icon({{
                iconUrl: 'https://maps.google.com/mapfiles/ms/icons/green-dot.png',
                iconSize: [32, 32]
            }})
        }}
    ).addTo({nome_mapa});

    var linha = L.polyline(
        [[{lat_palpite}, {lon_palpite}], [{lat_secreta}, {lon_secreta}]],
        {{color: 'red'}}
    ).addTo({nome_mapa});
    """

    janela.animar_pontos(pontos)

    janela.mapa_view.page().runJavaScript(script)

def nova_rodada():
    global lat_secreta, lon_secreta
    global lat_palpite, lon_palpite

    lat_secreta, lon_secreta = random.choice(cidades)
    print("NOVA COORDENADA SECRETA: ", lat_secreta, lon_secreta)

    lat_palpite = None
    lon_palpite = None

    janela.tempo_restante = 60
    janela.label_timer.setText("Tempo: 60")
    janela.timer_tempo.start(1000)

    mostrar_street_view()

    mostrar_mapa(janela.mapa_view)

class Backend(QObject):
    @pyqtSlot(float, float)
    def receberCoordenadas(self, lat, lng):
        global lat_palpite, lon_palpite
        lat_palpite = lat
        lon_palpite = lng
        print("palpite salvo:", lat, lng)

app = QApplication(sys.argv)

class JanelaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("GeoGuess Brasil")
        self.setGeometry(100, 100, 1200, 800)

        widget_central = QWidget()
        self.layout = QVBoxLayout()
        widget_central.setLayout(self.layout)
        self.setCentralWidget(widget_central)

        self.street_view = QWebEngineView()
        self.layout.addWidget(self.street_view)

        global navegador_global
        navegador_global = self.street_view

        self.mapa_view = QWebEngineView(self)
        self.mapa_view.setGeometry(20, 450, 400, 300)
        self.mapa_view.raise_()

        self.label_pontos = QLabel("", self)
        self.label_pontos.setGeometry(825, 50, 300, 80)
        self.label_pontos.setStyleSheet("""
            font-size: 32px;
            font-weight: bold;
            color: #00ff88;
            background-color: rgba(0,0,0,120);
            border-radius: 15px;
        """)

        self.timer_pontos = QTimer()
        self.timer_pontos.timeout.connect(self.atualizar_animacao)


        self.label_timer = QLabel("Tempo: 60", self)
        self.label_timer.setGeometry(850, 50, 200, 60)
        self.label_timer.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            color: white;
            background-color: rgba(0,0,0,120);
            border-radius: 10px;
        """)

        self.tempo_restante = 60

        self.timer_tempo = QTimer()
        self.timer_tempo.timeout.connect(self.atualizar_tempo)
        self.timer_tempo

        self.valor_final = 0
        self.contador = 0

        self.botao_confirmar = QPushButton("Confirmar Palpite")
        self.layout.addWidget(self.botao_confirmar)
        self.botao_confirmar.clicked.connect(confirmar_palpite)

        self.botao_nova = QPushButton("Jogar Novamente")
        self.layout.addWidget(self.botao_nova)
        self.botao_nova.clicked.connect(nova_rodada)

        self.anti_spoiler = QFrame(self)
        self.anti_spoiler.setStyleSheet("background-color: black;")
        self.anti_spoiler.setGeometry(100, 90, 180, 40)
        self.anti_spoiler.raise_()

        self.backend = Backend()
        self.canal = QWebChannel()
        self.canal.registerObject("backend", self.backend)
        self.mapa_view.page().setWebChannel(self.canal)

        mostrar_mapa(self.mapa_view)

    with open("estilo.qss.txt", "r") as arquivos_qss:
        estilo = arquivos_qss.read()
        app.setStyleSheet(estilo)

    def configurar_webchannel(self):
        self.mapa_view.page().setWebChannel(self.canal)

    def resizeEvent(self, event):
        largura  = self.width()
        altura = self.height()

        self.mapa_view.setGeometry(1400, altura - 390, 500, 300)
        self.anti_spoiler.setGeometry(100, 90, 200, 40)

        super().resizeEvent(event)

    def animar_pontos(self, valor):
        self.valor_final = valor
        self.contador = 0
        self.label_pontos.show()
        self.timer_pontos.start(20)

    def atualizar_animacao(self):
        passo = max(1, self.valor_final // 50)
        self.contador += passo

        if self.contador >= self.valor_final:
            self.contador = self.valor_final
            self.timer_pontos.stop()

        self.label_pontos.setText(f"+{self.contador} pontos")

    def atualizar_tempo(self):
        self.tempo_restante -= 1
        self.label_tempo.setText(f"Tempo: {self.tempo_restante}")

        if self.tempo_restante <= 0:
            self.timer_tempo.stop()
            confirmar_palpite()

janela = JanelaPrincipal()
mostrar_street_view()
janela.show()
sys.exit(app.exec_())