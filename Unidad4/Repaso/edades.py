def validar_edad(edad):
    if not 0<=edad<=120:
        raise ValueError("la edad debe ser de entre 0 y 120")
    return edad
print=int(input("la edad debe ser de entre 0 y 120 años:"))
