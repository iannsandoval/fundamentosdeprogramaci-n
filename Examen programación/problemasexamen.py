

class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def cumplir_anios(self):
        self.edad = self.edad + 1

    def presentarse(self):
        print(f"Soy {self.nombre}, un {self.especie} de {self.edad} años")


Nombre = "Max"
Especie = "Perro"
Edad = 2
mascota1 = Mascota(Nombre, Especie, Edad)

Nombre2 = "Luna"
Especie2 = "Gato"
Edad2 = 3
mascota2 = Mascota(Nombre2, Especie2, Edad2)

mascota1.cumplir_anios()
mascota1.presentarse()
mascota2.presentarse()
