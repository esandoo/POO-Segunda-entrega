from enum import Enum


class TipoPlaneta(Enum):
    GASEOSO = 1
    TERRESTRE = 2
    ENANO = 3


class Planeta:

    def __init__(self, nombre, satelites, masa, volumen, diametro,
                 distancia_sol, tipo, observable):

        self.nombre = nombre
        self.satelites = satelites
        self.masa = masa
        self.volumen = volumen
        self.diametro = diametro
        self.distancia_sol = distancia_sol
        self.tipo = tipo
        self.observable = observable


    def imprimir(self):

        print("\n===== DATOS DEL PLANETA =====")
        print("Nombre:", self.nombre)
        print("Satélites:", self.satelites)
        print("Masa:", self.masa, "kg")
        print("Volumen:", self.volumen, "km³")
        print("Diámetro:", self.diametro, "km")
        print("Distancia al Sol:", self.distancia_sol, "millones km")
        print("Tipo de planeta:", self.tipo.name)
        print("Observable a simple vista:", self.observable)
        print("==============================")


    def calcular_densidad(self):

        if self.volumen == 0:
            return 0

        return self.masa / self.volumen


    def es_planeta_exterior(self):

        UA = 149_597_870

        distancia_km = self.distancia_sol * 1_000_000
        distancia_ua = distancia_km / UA

        return distancia_ua > 3.4

# FUNCIONES PARA VALIDAR DATOS

def pedir_entero(mensaje):

    while True:
        try:
            valor = int(input(mensaje))
            return valor
        except ValueError:
            print("Error: Debe ingresar un número entero.")


def pedir_float(mensaje):

    while True:
        try:
            valor = float(input(mensaje))
            return valor
        except ValueError:
            print("Error: Debe ingresar un número válido.")


def pedir_tipo_planeta():

    while True:

        print("\nTipo de planeta:")
        print("1. GASEOSO")
        print("2. TERRESTRE")
        print("3. ENANO")

        opcion = pedir_entero("Seleccione el tipo de planeta: ")

        if opcion == 1:
            return TipoPlaneta.GASEOSO
        elif opcion == 2:
            return TipoPlaneta.TERRESTRE
        elif opcion == 3:
            return TipoPlaneta.ENANO
        else:
            print("Error: opción inválida. Debe elegir 1, 2 o 3.")


def pedir_booleano(mensaje):

    while True:

        valor = input(mensaje).lower()

        if valor == "si":
            return True
        elif valor == "no":
            return False
        else:
            print("Error: escriba 'si' o 'no'.")

def crear_planeta():

    print()

    nombre = input("Nombre del planeta: ")
    satelites = pedir_entero("Cantidad de satélites: ")
    masa = pedir_float("Masa (kg): ")
    volumen = pedir_float("Volumen (km³): ")
    diametro = pedir_entero("Diámetro (km): ")
    distancia_sol = pedir_float("Distancia al Sol (millones km): ")

    tipo = pedir_tipo_planeta()

    observable = pedir_booleano("¿Es observable a simple vista? (si/no): ")

    planeta = Planeta(
        nombre,
        satelites,
        masa,
        volumen,
        diametro,
        distancia_sol,
        tipo,
        observable
    )

    return planeta

def main():

    print("===== CREACIÓN DEL PLANETA 1 =====")
    planeta1 = crear_planeta()

    print("\n===== CREACIÓN DEL PLANETA 2 =====")
    planeta2 = crear_planeta()

    print("\n===== INFORMACIÓN DE LOS PLANETAS =====")

    planeta1.imprimir()
    planeta2.imprimir()

    print("\nDensidad de", planeta1.nombre, ":", planeta1.calcular_densidad())
    print("Densidad de", planeta2.nombre, ":", planeta2.calcular_densidad())

    print("\n¿", planeta1.nombre, "es un planeta exterior?",
          planeta1.es_planeta_exterior())

    print("¿", planeta2.nombre, "es un planeta exterior?",
          planeta2.es_planeta_exterior())


if __name__ == "__main__":
    main()