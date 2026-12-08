texto=input("¿Cuántos boletos necesitas?")
try:
    cantidad=int(texto)
    print(f"Boletos solicitados:{cantidad}")
except ValueError:
    print(f"Escribe un número entero")
print("Fin del registro")