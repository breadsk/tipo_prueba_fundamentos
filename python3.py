
clave = input("Ingrese su clave: ")
clave_correcta = "python123"

acceso = False

if clave == clave_correcta:
    print("Acceso concedido")
    acceso = True
else:
    print("Acceso denegado")
    acceso = False