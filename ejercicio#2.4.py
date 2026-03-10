import math

class Circulo:
    def __init__(self, radio: float):
        self.radio = radio

    def calcular_area(self) -> float:
        return math.pi * self.radio ** 2

    def calcular_perimetro(self) -> float:
        return 2 * math.pi * self.radio

    def mostrar_datos(self):
        print("CÍRCULO")
        print("Radio:", self.radio)
        print("Área:", self.calcular_area())
        print("Perímetro:", self.calcular_perimetro())
        print()


class Rectangulo:
    def __init__(self, base: float, altura: float):
        self.base = base
        self.altura = altura

    def calcular_area(self) -> float:
        return self.base * self.altura

    def calcular_perimetro(self) -> float:
        return 2 * (self.base + self.altura)

    def mostrar_datos(self):
        print("RECTÁNGULO")
        print("Base:", self.base)
        print("Altura:", self.altura)
        print("Área:", self.calcular_area())
        print("Perímetro:", self.calcular_perimetro())
        print()


class Cuadrado:
    def __init__(self, lado: float):
        self.lado = lado

    def calcular_area(self) -> float:
        return self.lado ** 2

    def calcular_perimetro(self) -> float:
        return 4 * self.lado

    def mostrar_datos(self):
        print("CUADRADO")
        print("Lado:", self.lado)
        print("Área:", self.calcular_area())
        print("Perímetro:", self.calcular_perimetro())
        print()


class TrianguloRectangulo:
    def __init__(self, base: float, altura: float):
        self.base = base
        self.altura = altura

    def calcular_area(self) -> float:
        return (self.base * self.altura) / 2

    def calcular_hipotenusa(self) -> float:
        return math.sqrt(self.base ** 2 + self.altura ** 2)

    def calcular_perimetro(self) -> float:
        return self.base + self.altura + self.calcular_hipotenusa()

    def tipo_triangulo(self) -> str:
        if self.base == self.altura:
            return "Isósceles"
        else:
            return "Escaleno"

    def mostrar_datos(self):
        print("TRIÁNGULO RECTÁNGULO")
        print("Base:", self.base)
        print("Altura:", self.altura)
        print("Área:", self.calcular_area())
        print("Perímetro:", self.calcular_perimetro())
        print("Hipotenusa:", self.calcular_hipotenusa())
        print("Tipo:", self.tipo_triangulo())
        print()

def pedir_valor_positivo(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
            if valor > 0:
                return valor
            else:
                print("Error: el valor debe ser mayor que 0.")
        except ValueError:
            print("Error: ingrese un número válido.")

def main():
    print("=== FIGURAS GEOMÉTRICAS ===\n")

    # CÍRCULO
    radio = pedir_valor_positivo("Ingrese el radio del círculo: ")
    circulo = Circulo(radio)

    # RECTÁNGULO
    base_rect = pedir_valor_positivo("\nIngrese la base del rectángulo: ")
    altura_rect = pedir_valor_positivo("Ingrese la altura del rectángulo: ")
    rectangulo = Rectangulo(base_rect, altura_rect)

    # CUADRADO
    lado = pedir_valor_positivo("\nIngrese el lado del cuadrado: ")
    cuadrado = Cuadrado(lado)

    # TRIÁNGULO RECTÁNGULO
    base_tri = pedir_valor_positivo("\nIngrese la base del triángulo rectángulo: ")
    altura_tri = pedir_valor_positivo("Ingrese la altura del triángulo rectángulo: ")
    triangulo = TrianguloRectangulo(base_tri, altura_tri)

    print("\n=== RESULTADOS ===\n")

    circulo.mostrar_datos()
    rectangulo.mostrar_datos()
    cuadrado.mostrar_datos()
    triangulo.mostrar_datos()


if __name__ == "__main__":
    main()