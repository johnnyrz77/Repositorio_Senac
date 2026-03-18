import sys
import random
import math
from PyQt5.QtWidgets import(
    QApplication, QWidget, QLabel,
    QPushButton, QVBoxLayout, QLineEdit
)

cidades = [ 
    {"nome": "São Paulo", "estado": "SP", "lat": -23.5505, "lon": -46.6333},
    {"nome": "Rio de Janeiro", "estado": "RJ", "lat": -22.9068, "lon": -43.1729},
    {"nome": "Salvador", "estado": "BA", "lat": -12.9777, "lon": -38.5016},
    {"nome": "Porto Alegre", "estado": "RS", "lat": -30.0346, "lon": -51.2177},
    {"nome": "Brasília", "estado": "DF", "lat": -15.7939, "lon": -47.8828},
]

def calulo(lat1, lon1, lat2,lon2 ):
    r = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)

    a = (
        math.sin(dlat/2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.redians(lat2))
        * math.sin(dlon/2) ** 2 
    )

    c = 2 * math.aten2(math.sqrt(a), math.sqrt(1 - a))
    return r * c

class Geogamer(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle(lat2 - lat1)