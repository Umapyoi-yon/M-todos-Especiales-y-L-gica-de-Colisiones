from p5 import *
from clases.clases import *

cuadrado = None
cuadrado2 = None

def setup():
    global cuadrado, cuadrado2
    size(600, 600)
    cuadrado  = Cuadrado(2, "#000000", 50, 50, 10,  0,  "#ffffff")
    cuadrado2 = Cuadrado(2, "#000000", 50, 50, 100, 0,  "#3A7C85")

def draw():
    background(200)         
    cuadrado.mover_rebotar()
    cuadrado.dibujar()
    cuadrado2.mover_rebotar()
    cuadrado2.dibujar()

run()