
numero1 = int(input("Ingrese el primer numero: "))
numero2 = int(input("Ingrese el segundo numero: "))

suma = numero1 + numero2
resta = numero1 - numero2
multiplicacion = numero1 * numero2


if numero2 == 0:
    print("No se puede dividir por cero")
else:
    division = numero1 // numero2
    residuo = numero1 % numero2
    print(f"El resultado de la division es: {division}")
    print(f"El resultado del residuo es: {residuo}")

print(f"El resultado de la suma es: {suma}")
print(f"El resultado de la resta es: {resta}")
print(f"El resultado de la multiplicacion es: {multiplicacion}")
