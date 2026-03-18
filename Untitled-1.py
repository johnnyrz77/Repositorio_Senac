class animal:
    def falar(self):
        raise NotImplementedError
    
class Cachorro(animal):
    def falar(self):
        return "au au"
    
class Gato(animal):
    def falar(self):
        return "miau"
    
class Vaca(animal):
    def falar(self):
        return "Muuu"
    
def ouvir_animal(animal):
    print(animal.falar())

animais = [Cachorro(), Gato(), Vaca()]

for animal in animais:
    ouvir_animal(animal)