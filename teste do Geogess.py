import sys
import os
import folium
import random
import requests
import math
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QVBoxLayout, QWidget, QFrame, QLabel
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QObject, pyqtSlot, QUrl
from PyQt5.QtWebChannel import QWebChannel


# ---------------------------
# BUSCAR COORDENADAS URBANAS
# ---------------------------

overpass_url = "https://overpass-api.de/api/interpreter"

query = """
[out:json][timeout:25];
area["ISO3166-1"="BR"][admin_level=2]->.searchArea;
(
    way["highway"="residential"](area.searchArea);
);
out center 500;
"""

response = requests.get(overpass_url, params={'data': query})
data = response.json()

coordenadas = []

for elemento in data["elements"]:
    if "center" in elemento:
        lat = elemento["center"]["lat"]
        lon = elemento["center"]["lon"]
        coordenadas.append((lat, lon))

print("Total encontrado:", len(coordenadas))

if not coordenadas:
    print("Erro: nenhuma coordenada encontrada!")
    sys.exit()

lat_secreta, lon_secreta = random.choice(coordenadas)
print("COORDENADA SECRETA:", lat_secreta, lon_secreta)


# ---------------------------
# FUNÇÕES
# ---------------------------

navegador_global = None


def mostrar_street_view():
    url = f"https://www.google.com/maps/@?api=1&map_action=pano&viewpoint={lat_secreta},{lon_secreta}"
    navegador_global.load(QUrl(url))


def mostrar_mapa():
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
    document.addEventListener("DOMContentLoaded", function() {{
        var backend;
        var marker;

        new QWebChannel(qt.webChannelTransport, function(channel) {{
            backend = channel.objects.backend;
        }});

        function addMarker(e){{
            if (marker) {{
                {nome_mapa}.removeLayer(marker);
            }}

            marker = L.marker(e.latlng).addTo({nome_mapa});
            backend.receberCoordenadas(e.latlng.lat, e.latlng.lng);
        }}

        {nome_mapa}.on('click', addMarker);
    }});
    </script>
    """

    mapa.get_root().html.add_child(folium.Element(click_script))
    mapa.save("mapa.html")

    caminho = os.path.abspath("mapa.html")
    navegador_global.load(QUrl.fromLocalFile(caminho))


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
    if distancia <= 50:
        return 5000
    elif distancia <= 200:
        return 4000
    elif distancia <= 500:
        return 3000
    elif distancia <= 1000:
        return 2000
    else:
        return 1000


# ---------------------------
# BACKEND
# ---------------------------

class Backend(QObject):
    def __init__(self, label_pontos):
        super().__init__()
        self.label_pontos = label_pontos

    @pyqtSlot(float, float)
    def receberCoordenadas(self, lat, lng):
        distancia = calcular_distancia(lat, lng, lat_secreta, lon_secreta)
        pontos = calcular_pontos(distancia)

        print("Distância:", round(distancia, 2), "km")
        print("Pontos:", pontos)

        self.label_pontos.setText(f"Pontos: {pontos}")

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
            [[{lat}, {lng}], [{lat_secreta}, {lon_secreta}]],
            {{color: 'red'}}
        ).addTo({nome_mapa});
        """

        navegador_global.page().runJavaScript(script)


# ---------------------------
# INTERFACE
# ---------------------------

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

        self.navegador = QWebEngineView()
        global navegador_global
        navegador_global = self.navegador
        self.layout.addWidget(self.navegador)

        self.botao_palpite = QPushButton("Fazer Palpite")
        self.layout.addWidget(self.botao_palpite)

        self.label_pontos = QLabel("Pontos: 0")
        self.label_pontos.setStyleSheet("font-size: 18px; color: blue;")
        self.layout.addWidget(self.label_pontos)

        self.anti_spoiler = QFrame(self)
        self.anti_spoiler.setStyleSheet("background-color: black;")
        self.anti_spoiler.setGeometry(100, 90, 180, 40)
        self.anti_spoiler.raise_()

        self.botao_palpite.clicked.connect(mostrar_mapa)

        self.backend = Backend(self.label_pontos)
        self.canal = QWebChannel()
        self.canal.registerObject("backend", self.backend)

        self.navegador.loadFinished.connect(self.configurar_webchannel)

    def configurar_webchannel(self):
        self.navegador.page().setWebChannel(self.canal)

    def resizeEvent(self, event):
        self.anti_spoiler.setGeometry(100, 90, 180, 40)
        super().resizeEvent(event)


janela = JanelaPrincipal()
mostrar_street_view()
janela.show()
sys.exit(app.exec_())