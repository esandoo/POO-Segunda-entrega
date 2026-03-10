from enum import Enum

class TipoCombustible(Enum):
    GASOLINA = 1
    BIOETANOL = 2
    DIESEL = 3
    BIODIESEL = 4
    GAS_NATURAL = 5

class TipoAutomovil(Enum):
    CIUDAD = 1
    SUBCOMPACTO = 2
    COMPACTO = 3
    FAMILIAR = 4
    EJECUTIVO = 5
    SUV = 6

class Color(Enum):
    BLANCO = 1
    NEGRO = 2
    ROJO = 3
    NARANJA = 4
    AMARILLO = 5
    VERDE = 6
    AZUL = 7
    VIOLETA = 8

class Automovil:

    def __init__(self, marca, modelo, motor, tipo_combustible,
                 tipo_automovil, numero_puertas, cantidad_asientos,
                 velocidad_maxima, color):

        self.marca = marca
        self.modelo = modelo
        self.motor = motor
        self.tipo_combustible = tipo_combustible
        self.tipo_automovil = tipo_automovil
        self.numero_puertas = numero_puertas
        self.cantidad_asientos = cantidad_asientos
        self.velocidad_maxima = velocidad_maxima
        self.color = color
        self.velocidad_actual = 0

    def get_velocidad_actual(self):
        return self.velocidad_actual

    def set_velocidad_actual(self, velocidad):

        if velocidad > self.velocidad_maxima:
            print("No se puede establecer una velocidad superior a la máxima.")
            self.velocidad_actual = self.velocidad_maxima
        elif velocidad < 0:
            print("La velocidad no puede ser negativa.")
            self.velocidad_actual = 0
        else:
            self.velocidad_actual = velocidad

    def acelerar(self, incremento):

        nueva_velocidad = self.velocidad_actual + incremento

        if nueva_velocidad > self.velocidad_maxima:
            print("La velocidad supera la máxima. Se ajustará a la velocidad máxima.")
            self.velocidad_actual = self.velocidad_maxima
        else:
            self.velocidad_actual = nueva_velocidad

        print("Velocidad actual =", self.velocidad_actual)

    def desacelerar(self, decremento):

        nueva_velocidad = self.velocidad_actual - decremento

        if nueva_velocidad < 0:
            print("La velocidad no puede ser negativa. El automóvil se detendrá.")
            self.velocidad_actual = 0
        else:
            self.velocidad_actual = nueva_velocidad

        print("Velocidad actual =", self.velocidad_actual)

    def frenar(self):

        self.velocidad_actual = 0
        print("El carro se empezara a detener")
        print("Velocidad actual =", self.velocidad_actual)
        print("El carro se ha detenido")

    def calcular_tiempo_llegada(self, distancia):

        if self.velocidad_actual == 0:
            print("El automóvil está detenido.")
            return 0

        return distancia / self.velocidad_actual
    
    def calcular_tiempo_llegada(self, distancia):

        if self.velocidad_actual == 0:
            print("El automóvil está detenido.")
            return 0

        return distancia / self.velocidad_actual
    
    def imprimir(self):

        print("\nDATOS DEL AUTOMÓVIL")
        print("Marca =", self.marca)
        print("Modelo =", self.modelo)
        print("Motor =", self.motor)
        print("Tipo de combustible =", self.tipo_combustible.name)
        print("Tipo de automóvil =", self.tipo_automovil.name)
        print("Número de puertas =", self.numero_puertas)
        print("Cantidad de asientos =", self.cantidad_asientos)
        print("Velocidad máxima =", self.velocidad_maxima)
        print("Color =", self.color.name)

def pedir_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Ingrese un número válido")

print("INGRESE LOS DATOS DEL AUTOMÓVIL\n")

marca = input("Marca: ")
modelo = pedir_entero("Modelo (año): ")
motor = pedir_entero("Motor (litros): ")

while True:
    try:
        print("\nTipo de combustible")
        print("1 Gasolina")
        print("2 Bioetanol")
        print("3 Diesel")
        print("4 Biodiesel")
        print("5 Gas natural")

        opcion = int(input("Seleccione: "))
        tipo_combustible = TipoCombustible(opcion)
        break

    except ValueError:
        print("Opción inválida, intente nuevamente.")

while True:
    try:
        print("\nTipo de automóvil")
        print("1 Ciudad")
        print("2 Subcompacto")
        print("3 Compacto")
        print("4 Familiar")
        print("5 Ejecutivo")
        print("6 SUV")

        opcion = int(input("Seleccione: "))
        tipo_auto = TipoAutomovil(opcion)
        break

    except ValueError:
        print("Opción inválida, intente nuevamente.")

puertas = pedir_entero("Número de puertas: ")
asientos = pedir_entero("Cantidad de asientos: ")
velocidad_max = pedir_entero("Velocidad máxima: ")

while True:
    try:
        print("\nColor")
        print("1 Blanco")
        print("2 Negro")
        print("3 Rojo")
        print("4 Naranja")
        print("5 Amarillo")
        print("6 Verde")
        print("7 Azul")
        print("8 Violeta")

        opcion = int(input("Seleccione: "))
        color = Color(opcion)
        break

    except ValueError:
        print("Opción inválida, intente nuevamente.")

auto1 = Automovil(
    marca,
    modelo,
    motor,
    tipo_combustible,
    tipo_auto,
    puertas,
    asientos,
    velocidad_max,
    color
)

auto1.imprimir()

auto1.set_velocidad_actual(100)
print("Velocidad actual =", auto1.get_velocidad_actual())

auto1.acelerar(20)
auto1.desacelerar(50)
distancia = int(input("\nIngrese la distancia a recorrer (km): "))

tiempo = auto1.calcular_tiempo_llegada(distancia)

if tiempo != 0:
    print("Tiempo estimado de llegada =", tiempo, "horas")

auto1.frenar()



