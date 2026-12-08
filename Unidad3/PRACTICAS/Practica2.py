import sys
if len (sys.argv) != 3:
    sys.exit("Uso: python suma.py NUMERO")
numero1= float(sys.argv[1])
numero2= float(sys.argv[2])
suma=numero1+numero2
print("La suma es:", suma)