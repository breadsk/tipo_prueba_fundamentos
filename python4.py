

numero_entero = int(input("Ingrese un numero entero: "))
cuadrado = 0

if numero_entero > 0:
    cuadrado = numero_entero**2
elif numero_entero < 0:
    print("Has ingresado un numero negativo, no podemos calcular eso")
else:
    print("Has ingresado el cero, no podemos calcular eso")