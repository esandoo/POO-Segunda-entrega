from enum import Enum

class TipoCuenta(Enum):
    AHORROS = "AHORROS"
    CORRIENTE = "CORRIENTE"

class CuentaBancaria:

    def __init__(self, nombres_titular, apellidos_titular, numero_cuenta, tipo_cuenta):
        self.nombres_titular = nombres_titular
        self.apellidos_titular = apellidos_titular
        self.numero_cuenta = numero_cuenta
        self.tipo_cuenta = tipo_cuenta
        self.saldo = 0.0

    def imprimir(self):
        print("\n===== DATOS DE LA CUENTA =====")
        print("Nombres del titular:", self.nombres_titular)
        print("Apellidos del titular:", self.apellidos_titular)
        print("Número de cuenta:", self.numero_cuenta)
        print("Tipo de cuenta:", self.tipo_cuenta.value)
        print("Saldo actual:", self.saldo)
        print("================================\n")

    def consultar_saldo(self):
        print("El saldo actual es:", self.saldo)

    def consignar(self, valor):
        if valor > 0:
            self.saldo += valor
            print(f"Se ha consignado ${valor}. Nuevo saldo: ${self.saldo}")
        else:
            print("Error: El valor a consignar debe ser mayor que cero.")

    def retirar(self, valor):
        if valor > 0 and valor <= self.saldo:
            self.saldo -= valor
            print(f"Se ha retirado ${valor}. Nuevo saldo: ${self.saldo}")
        else:
            print("Error: No se puede retirar ese valor.")

class SistemaBancario:

    def leer_entero(self, mensaje):
        while True:
            try:
                return int(input(mensaje))
            except ValueError:
                print("Error: debe ingresar un número entero válido.")

    def leer_float(self, mensaje):
        while True:
            try:
                return float(input(mensaje))
            except ValueError:
                print("Error: debe ingresar un número válido.")

    def crear_cuenta(self):
        print("===== CREACIÓN DE CUENTA BANCARIA =====")

        nombres = input("Ingrese los nombres del titular: ")
        apellidos = input("Ingrese los apellidos del titular: ")

        numero = self.leer_entero("Ingrese el número de cuenta: ")

        while True:
            print("\nSeleccione el tipo de cuenta:")
            print("1. AHORROS")
            print("2. CORRIENTE")

            opcion = self.leer_entero("Digite opción (1 o 2): ")

            if opcion == 1:
                tipo = TipoCuenta.AHORROS
                break
            elif opcion == 2:
                tipo = TipoCuenta.CORRIENTE
                break
            else:
                print("Opción inválida.")

        return CuentaBancaria(nombres, apellidos, numero, tipo)

    def ejecutar_menu(self, cuenta):

        while True:
            print("\n===== MENÚ =====")
            print("1. Ver datos de la cuenta")
            print("2. Consultar saldo")
            print("3. Consignar dinero")
            print("4. Retirar dinero")
            print("5. Salir")

            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                cuenta.imprimir()

            elif opcion == "2":
                cuenta.consultar_saldo()

            elif opcion == "3":
                valor = self.leer_float("Ingrese valor a consignar: ")
                cuenta.consignar(valor)

            elif opcion == "4":
                valor = self.leer_float("Ingrese valor a retirar: ")
                cuenta.retirar(valor)

            elif opcion == "5":
                print("Gracias por usar el sistema bancario.")
                break

            else:
                print("Opción inválida.")

if __name__ == "__main__":

    sistema = SistemaBancario()
    cuenta = sistema.crear_cuenta()
    sistema.ejecutar_menu(cuenta)