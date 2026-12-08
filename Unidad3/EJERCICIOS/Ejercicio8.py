"""Eliminar un borrador y avisar si el archivo no existe."""
import os  # Permite usar os.remove() para eliminar archivos.
try:
    # Busca el archivo en la carpeta de trabajo e intenta eliminarlo.
    os.remove("borrador_inexistente.txt")
except FileNotFoundError:
    # Si Python no encuentra el archivo, muestra este aviso.
    print("El borrador ya no existe.")