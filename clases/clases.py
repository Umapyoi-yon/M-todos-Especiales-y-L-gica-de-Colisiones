from p5 import *

class Borde:
    def __init__(self, grosor, color):
        self.grosor = grosor
        self.color = color

    def __str__(self):
        return f"Borde[grosor={self.grosor}, color={self.color}]"


class dimension:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def __str__(self):
        return f"Dimension[width={self.width}, height={self.height}]"


class posicion:
    def __init__(self, coord_x, coord_y):
        self.coord_x = coord_x
        self.coord_y = coord_y

    def __str__(self):
        return f"Posicion[coord_x={self.coord_x}, coord_y={self.coord_y}]"


class Cuadrado:
    def __init__(self, borde_grosor, borde_color, width, height, x, y, relleno):
        self.borde = Borde(borde_grosor, borde_color)
        self.dimension = dimension(width, height)
        self.posicion = posicion(x, y)
        self.color_relleno = relleno
        # Atributos de velocidad para el movimiento y rebote
        self.vel_x = 3  # velocidad en el eje X
        self.vel_y = 2  # velocidad en el eje Y

    def __str__(self):
        return (f"Cuadrado[\n"
                f"  {self.borde},\n"
                f"  {self.dimension},\n"
                f"  {self.posicion},\n"
                f"  relleno={self.color_relleno}\n"
                f"]")

    def dibujar(self):
        stroke_weight(self.borde.grosor)
        stroke(self.borde.color)
        fill(self.color_relleno)
        rect(self.posicion.coord_x, self.posicion.coord_y, self.dimension.width, self.dimension.height)

    def mover_rebotar(self):
        # Actualizar posición sumando la velocidad actual
        self.posicion.coord_x += self.vel_x
        self.posicion.coord_y += self.vel_y

        # Rebotar en el borde derecho e izquierdo
        if self.posicion.coord_x + self.dimension.width >= 600:
            self.posicion.coord_x = 600 - self.dimension.width  # corregir posición
            self.vel_x *= -1  # invertir dirección X

        if self.posicion.coord_x <= 0:
            self.posicion.coord_x = 0  # corregir posición
            self.vel_x *= -1  # invertir dirección X

        # Rebotar en el borde inferior y superior
        if self.posicion.coord_y + self.dimension.height >= 600:
            self.posicion.coord_y = 600 - self.dimension.height  # corregir posición
            self.vel_y *= -1  # invertir dirección Y

        if self.posicion.coord_y <= 0:
            self.posicion.coord_y = 0  # corregir posición
            self.vel_y *= -1  # invertir dirección Y