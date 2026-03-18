class midia:
    def exibir_info(self):
        raise NotImplementedError

class Livro(midia):
    def exibir_info(self):
        return "1984", "George Orwell", 328
    
class Filme(midia):
    def exiber_info(self):
        return "Inception", "Christopher Nolan", 148

class Musica(midia):
    def exiber_info(self):
        return "Bohemian Rhapsody", "Queen", 354

def ver_info(midia):
    print(midia.exibir_info())

midias = [Livro(), Filme(), Musica()]

for midia in midias:
    ver_info(midia)