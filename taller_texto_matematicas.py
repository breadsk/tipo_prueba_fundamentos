print("="* 55)
print("=========Taller de fundamentos de programación=========")
print("="* 55)


while True:
    # Mostrar menu principal
    print("\n---MENU PRINCIPAL---")
    print("1. Convertir texto a MAYUSCULAS")#ok
    print("2. Convertir texto a minúsculas")
    print("3. Verificar si es número (isDigit)")
    print("4. Verificar si es solo letras (isAlpha)")
    print("5. Buscar una palabra en el texto (find)")
    print("6. Dividir texto en palabras (split)")
    print("7. Contar caracteres del texto (len)")
    print("8. Convertir a formato título (title)")
    print("9. CALCULADORA (+,-,*,//,%)")
    print("10. Comparar dos números")
    print("11. Saber si un numero es par o impar")
    print("12. Salir del programa")

    #Pedir opcion 
    opcion = input("\nElige una opción (1-12)")

    
    if opcion == "12":
        print(f"Gracias por usar mi programa, hasta luego")
        break

    # =========== Opciones de Texto ============
    if opcion in ["1","2","3","4","5","6","7","8"]:
        texto = input("Ingrese un texto: ")

    #Opcion 1: upper()
    if opcion == "1":
        resultado = texto.upper()
        print(f"Texto original: {texto}")
        print(f"Texto en MAYUSCULAS: {resultado}")
    #Opcion 2: lower()
    elif opcion == "2":
        resultado = texto.lower()
        print(f"Texto original: {texto}")
        print(f"Texto en minuscula: {resultado}")
    #Opcion 3: isdigit()
    elif opcion == "3":
        if texto.isdigit():
            print(f"El texto '{texto}' contiene solo números")
        else:
            print(f"El texto '{texto} No es números'")
    elif opcion == "4":
    #Opcion 4: isalpha()
        if texto.isalpha():
            print(f"El texto '{texto}' SI contiene solo letras")
        else:
            # if aninado para más detalles
            if texto.isdigit():
                print(f"El texto '{texto}' contiene solo números")
            elif " " in texto:
                print(f"El texto '{texto}' contiene espacios")
            else:
                print(f"El texto '{texto}' tiene números o simbolos")
    #Opcion 5: find()
    elif opcion == "5":
        if texto == "":
            print("El texto esta vacio!!!!")
        else:
            palabra = input("¿Que palabra deseas buscar?: ")
            posicion = texto.find(palabra)

            if posicion == -1:
                print(f"La palabra '{palabra}' NO se encontro")
            else:
                print(f"La palabra '{palabra}' está en la posición {posicion}")
    #Opcion 6: split()
    elif opcion == "6":
        if texto == "":
            print("El texto esta vacio")
        else:
            palabras = texto.split()
            cantidad = len(palabras)
            print(f"El texto tiene {cantidad} palabra(s)")
            print(f"Palabras {palabras}")
    #Opcion 7: len()
    elif opcion == "7":
        longitud = len(texto)
        print(f"El texto '{texto}' tiene {longitud} caracteres")

        if longitud == 0:
            print("El texto esta vacio")
        elif longitud == 1:
            print("Solo 1 caracter")
        else:
            print(f"Tiene {longitud} caracteres")

    else:
        print(f"ERROR: La opcion '{opcion}' no es valida")
        print("Por favor, elige un numero del 1 al 12")

        #Pause antes de contuar
        input("\nPresiona ENter para contunuar...")