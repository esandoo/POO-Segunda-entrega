class Persona:
    def __init__(self, nombre, apellido, numero_documento, año_nacimiento):
        self.nombre = nombre
        self.apellido = apellido
        self.numero_documento = numero_documento
        self.año_nacimiento = año_nacimiento

    def mostrar_datos_personales(self):
        print("\n===== DATOS PERSONALES =====")
        print(f"Nombre: {self.nombre}")
        print(f"Apellido: {self.apellido}")
        print(f"Número de documento: {self.numero_documento}")
        print(f"Año de nacimiento: {self.año_nacimiento}")
        print("============================\n")

def leer_documento():
    while True:
        try:
            año = int(input("Ingrese el numero de documento: "))
            return año
        except ValueError:
            print("Error: Debe ingresar un número válido.")

def leer_año():
    while True:
        try:
            año = int(input("Ingrese el año de nacimiento: "))
            return año
        except ValueError:
            print("Error: Debe ingresar un número válido.")

def main():

    print("=== CREACIÓN DE PERSONA 1 ===")
    nombre1 = input("Ingrese el nombre: ")
    apellido1 = input("Ingrese el apellido: ")
    numero_documento1 = leer_documento()
    año_nacimiento1 = leer_año()

    persona1 = Persona(nombre1, apellido1, numero_documento1, año_nacimiento1)

    print("\n=== CREACIÓN DE PERSONA 2 ===")
    nombre2 = input("Ingrese el nombre: ")
    apellido2 = input("Ingrese el apellido: ")
    numero_documento2 = input("Ingrese el número de documento: ")
    año_nacimiento2 = leer_año()

    persona2 = Persona(nombre2, apellido2, numero_documento2, año_nacimiento2)

    persona1.mostrar_datos_personales()
    persona2.mostrar_datos_personales()


if __name__ == "__main__":
    main()