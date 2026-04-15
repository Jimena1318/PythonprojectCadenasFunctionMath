#Desarrolle un programa que permita calcular las áreas de figuras planas y los volúmenes de
#los sólidos, ingresando los valores por teclado y teniendo en cuenta la implementación de
#funciones y la librería math, si es el caso.

#   a)  FIGURAS PLANAS
#Importamos la Libreria
import math

# Para Calcular Áreas de figuras planas

#         Area del Cuadrado

#Entradas
lado:int =  int(input("Ingrese el lado del cuadrado: "))

#Proceso
def calcularAreaCuadrado(l):
    area = l * l
    return area

#Invocamos la funcion
resultado = calcularAreaCuadrado(lado)

#Salida
print("El area del cuadrado es:",resultado)

##       Area del Rectangulo

#Entradas
base:int = int(input("Ingrese la base: "))
altura:int = int(input("Ingrese la altura: "))

#Proceso
def calcularAreaRectangulo(b,a):
    area = b * a
    return area

#Invocamos la funcion
resultado = calcularAreaRectangulo(base,altura)

#Salida
print("El area del rectangulo es:",resultado)

###   Area del Triángulo
#Entradas
base:int = int(input("Ingrese la base: "))
altura:int = int(input("Ingrese la altura: "))

#Proceso
def calcularAreaTriangulo(b,a):
    area = (b * a) / 2
    return area

#Invocamos la funcion
resultado = calcularAreaTriangulo(base,altura)

#Salida
print("El area del triangulo es:",resultado)

####       Area del paralelogramo
#Entradas
base:int = int(input("Ingrese la base: "))
altura:int = int(input("Ingrese la altura: "))

#Proceso
def calcularAreaParalelogramo(b,a):
    area = b * a
    return area

#Invocamos la funcion
resultado = calcularAreaParalelogramo(base,altura)

#Salida
print("El area del paralelogramo es:",resultado)

#####     Area del Trapecio
#Entradas
baseMayor:int = int(input("Ingrese la base mayor: "))
baseMenor:int = int(input("Ingrese la base menor: "))
altura:int = int(input("Ingrese la altura: "))

#Proceso
def calcularAreaTrapecio(B,b,a):
    area = ((B + b) * a) / 2
    return area

#Invocamos la funcion
resultado = calcularAreaTrapecio(baseMayor,baseMenor,altura)

#Salida
print("El area del trapecio es:",resultado)

######    Area del Circulo
#Entradas
radio:float = float(input("Ingrese el radio: "))

#Proceso
def calcularAreaCirculo(r):
    area = math.pi * r**2
    return area

#Invocamos la funcion
resultado = calcularAreaCirculo(radio)

#Salida
print("El area del circulo es:",resultado)

#######     Area del Rombo
#Entradas
diagonalMayor:int = int(input("Ingrese la diagonal mayor: "))
diagonalMenor:int = int(input("Ingrese la diagonal menor: "))

#Proceso
def calcularAreaRombo(D,d):
    area = (D * d) / 2
    return area

#Invocamos la funcion
resultado = calcularAreaRombo(diagonalMayor,diagonalMenor)

#Salida
print("El area del rombo es:",resultado)

########    Area del Poligono Regular
#Entradas
perimetro:float = float(input("Ingrese el perimetro: "))
apotema:float = float(input("Ingrese la apotema: "))

#Proceso
def calcularAreaPoligonoRegular(p,a):
    area = (p * a) / 2
    return area

#Invocamos la funcion
resultado = calcularAreaPoligonoRegular(perimetro,apotema)

#Salida
print("El area del poligono regular es:",resultado)

#     b)  VOLUMEN SOLIDOS

# Volumen del Cubo
#Entradas
lado:int = int(input("Ingrese el lado del cubo: "))

#Proceso
def calcularVolumenCubo(l):
    volumen = l * l * l
    return volumen

#Invocamos la funcion
resultado = calcularVolumenCubo(lado)

#Salida
print("El volumen del cubo es:",resultado)

##        Volumen del Paralelepipedo
#Entradas
largo:int = int(input("Ingrese el largo: "))
ancho:int = int(input("Ingrese el ancho: "))
altura:int = int(input("Ingrese la altura: "))

#Proceso
def calcularVolumenParalelepipedo(l,b,h):
    volumen = l * b * h
    return volumen

#Invocamos la funcion
resultado = calcularVolumenParalelepipedo(largo,ancho,altura)

#Salida
print("El volumen del paralelepipedo es:",resultado)

###       Volumen Cilindro
#Entradas
radio:float = float(input("Ingrese el radio: "))
altura:float = float(input("Ingrese la altura: "))

#Proceso
def calcularVolumenCilindro(r,h):
    volumen = math.pi * r**2 * h
    return volumen

#Invocamos la funcion
resultado = calcularVolumenCilindro(radio,altura)

#Salida
print("El volumen del cilindro es:",resultado)

####      Volumen de la Esfera
#Entradas
radio:float = float(input("Ingrese el radio: "))

#Proceso
def calcularVolumenEsfera(r):
    volumen = (4/3) * math.pi * r**3
    return volumen

#Invocamos la funcion
resultado = calcularVolumenEsfera(radio)

#Salida
print("El volumen de la esfera es:",resultado)


#####       Volumen del Cono
#Entradas
radio:float = float(input("Ingrese el radio: "))
altura:float = float(input("Ingrese la altura: "))

#Proceso
def calcularVolumenCono(r,h):
    volumen = (1/3) * math.pi * r**2 * h
    return volumen

#Invocamos la funcion
resultado = calcularVolumenCono(radio,altura)

#Salida
print("El volumen del cono es:",resultado)