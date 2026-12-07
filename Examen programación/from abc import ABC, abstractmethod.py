from abc import ABC, abstractmethod


# Problema 1

class Mascota:
    def _init_(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def cumplir_anios(self):
        self.edad = self.edad + 1

    def presentarse(self):
        print(f"Soy {self.nombre}, un {self.especie} de {self.edad} años")


Nombre1 = "Max"
Especie1 = "Perro"
Edad1 = 2
mascota1 = Mascota(Nombre1, Especie1, Edad1)

Nombre2 = "Luna"
Especie2 = "Gato"
Edad2 = 3
mascota2 = Mascota(Nombre2, Especie2, Edad2)

mascota1.cumplir_anios()
mascota1.presentarse()
mascota2.presentarse()


# Problema 2

class Producto:
    def _init_(self, nombre, precio, disponible):
        self.nombre = nombre
        self.precio = precio
        self.disponible = disponible

    def mostrar(self):
        print(f"{self.nombre}: ${self.precio}, quedan {self.disponible}")

    def vender(self, C):
        if C > 0:
            if C <= self.disponible:
                T = self.precio * C
                self.disponible = self.disponible - C
                print(f"Total de la venta: ${T}")
            else:
                print("No hay suficientes piezas")
        else:
            print("La cantidad de piezas debe ser mayor a 0")


producto1 = Producto("cuadernos", 45, 10)
producto2 = Producto("plumas", 12, 3)

P = producto1
C = 4
P.vender(C)

P = producto2
C = 5
P.vender(C)

producto1.mostrar()
producto2.mostrar()


# Problema 3

class Empleado:
    def _init_(self, nombre, sueldo):
        self.nombre = nombre
        self.sueldo = sueldo

    def presentarse(self, puesto, dato):
        print(f"Soy {puesto}, mi sueldo es ${self.sueldo} y {dato}")


class Cocinero(Empleado):
    def _init_(self, nombre, sueldo, especialidad):
        super()._init_(nombre, sueldo)
        self.especialidad = especialidad

    def cocinar(self):
        print(f"{self.nombre} está cocinando {self.especialidad}")


class Cajero(Empleado):
    def _init_(self, nombre, sueldo, caja):
        super()._init_(nombre, sueldo)
        self.caja = caja

    def cobrar(self, monto):
        print(f"{self.nombre} está cobrando ${monto} en caja {self.caja}")


Cocinero1 = Cocinero("Héctor", 12000, "Enchiladas")
Cajero1 = Cajero("Luis", 10000, 4)
Monto = 500

Cocinero1.presentarse("Cocinero", "mi especialidad es " + Cocinero1.especialidad)
Cajero1.presentarse("Cajero", f"mi número de caja es {Cajero1.caja}")
Cocinero1.cocinar()
Cajero1.cobrar(Monto)


# Problema 4

class Boleto(ABC):
    def _init_(self, pelicula):
        self.pelicula = pelicula

    @abstractmethod
    def precio(self):
        pass


class BoletoGeneral(Boleto):
    def precio(self):
        return 80


class BoletoEstudiante(Boleto):
    def precio(self):
        return 50


class BoletoVIP(Boleto):
    def precio(self):
        return 150


pelicula = "Narnia"

boleto1 = BoletoGeneral(pelicula)
boleto2 = BoletoEstudiante(pelicula)
boleto3 = BoletoVIP(pelicula)

precio1 = boleto1.precio()
precio2 = boleto2.precio()
precio3 = boleto3.precio()

total = precio1 + precio2 + precio3

print("Precio general:", precio1)
print("Precio estudiante:", precio2)
print("Precio VIP:", precio3)
print("Total:", total)

try:
    boleto4 = Boleto(pelicula)
except TypeError:
    print("No se puede crear un boleto sin tipo")


# Problema 5

class Libro:
    def _init_(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponible = True


class Lector:
    def _init_(self, nombre):
        self.nombre = nombre
        self.tiene_libro = False
        self.libro_prestado = None

    def pedir_prestado(self, libro):
        if self.tiene_libro:
            print(f"{self.nombre} ya tiene un libro prestado")
        elif not libro.disponible:
            print(f"{libro.titulo} no está disponible")
        else:
            libro.disponible = False
            self.tiene_libro = True
            self.libro_prestado = libro
            print(f"{self.nombre} se llevó {libro.titulo}")

    def devolver(self):
        if self.tiene_libro:
            self.libro_prestado.disponible = True
            print(f"{self.nombre} devolvió {self.libro_prestado.titulo}")
            self.tiene_libro = False
            self.libro_prestado = None


libro1 = Libro("Cien años de soledad", "Gabriel García Márquez")
libro2 = Libro("Pedro Páramo", "Juan Rulfo")

Ana = Lector("Ana")
Luis = Lector("Luis")

Ana.pedir_prestado(libro1)
Luis.pedir_prestado(libro1)
Ana.pedir_prestado(libro2)
Ana.devolver()
Luis.pedir_prestado(libro1)