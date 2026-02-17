# Clase Coche
class Coche:

    def __init__(self, marca, modelo, color):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.velocidad = 0

    def acelerar(self, velocidad):
        self.velocidad = self.velocidad + velocidad

    def frenar(self, velocidad):
        self.velocidad = self.velocidad - velocidad
        if self.velocidad < 0:
            self.velocidad = 0

    def mostrar_info(self):
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Color:", self.color)
        print("Velocidad:", self.velocidad)


# Clase CuentaBancaria
class CuentaBancaria:

    def __init__(self, titular):
        self.titular = titular
        self.saldo = 0

    def depositar(self, cantidad):
        self.saldo = self.saldo + cantidad

    def retirar(self, cantidad):
        if cantidad <= self.saldo:
            self.saldo = self.saldo - cantidad
        else:
            print("No hay suficiente saldo")

    def mostrar_saldo(self):
        print("Titular:", self.titular)
        print("Saldo:", self.saldo)


# Clase Rectangulo
class Rectangulo:

    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto

    def calcular_area(self):
        area = self.ancho * self.alto
        return area

    def calcular_perimetro(self):
        perimetro = 2 * (self.ancho + self.alto)
        return perimetro

    def mostrar_info(self):
        print("Ancho:", self.ancho)
        print("Alto:", self.alto)
        print("Área:", self.calcular_area())
        print("Perímetro:", self.calcular_perimetro())


# Ejemplo rápido de uso

c1 = Coche("Nissan", "Tsuru", "Blanco")
c1.acelerar(60)
c1.frenar(20)
c1.mostrar_info()

print("-----------")

cuenta1 = CuentaBancaria("Juan")
cuenta1.depositar(500)
cuenta1.retirar(200)
cuenta1.mostrar_saldo()

print("-----------")

r1 = Rectangulo(4, 8)
r1.mostrar_info()
