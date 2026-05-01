
valor_bool1 = input("Ingrese el primer valor True/False: ").lower()
valor_bool2 = input("Ingrese el segundo valor True/False: ").lower()

v1 = False
v2 = False

if valor_bool1 == "true":
    v1 = True
else:
    v1 = False

if valor_bool2 == "true":
    v2 = True
else:
    v2 = False

#
resultado_and = v1 and v2
resultado_or = v1 or v2

print(f"El resultado de usar AND es {resultado_and}")
print(f"El resultado de usar OR es {resultado_or}")
