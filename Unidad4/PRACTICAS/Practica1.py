def suma(a,b):
    return a+b
def resta(a,b):
    return a-b
def multiplicacion(a,b):
    return a* b
def division(a,b):
    return a/ b
try:
    numero1= float(input("Escribe el primer numero:"))
    numero2= float(input("Escribe el segundo numero"))
    print("\n resultado")
    print("suma:",suma(numero1, numero2))
    print("resta:",resta(numero1, numero2))
    print("multiplicacion:",multiplicacion(numero1, numero2))
    print("division:",division(numero1, numero2))
except ValueError:
    print("Error debes de escribir solo numeros")
except ZeroDivisionError:
    print("no se puede dividir entre 0")
    print("suma:",suma(numero1, numero2))
    print("resta:",resta(numero1, numero2))
    print("multiplicacion:",multiplicacion(numero1, numero2))
else:
    print("\n operacion realizada")
finally:
    print("Fin del programa")