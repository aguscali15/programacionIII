# 3- Estadisticas hasta ingresar cero
suma_total = 0
cantidad = 0

print("Ingrese numeros (el programa termina cuando ingresa 0):")
numero = float(input("Ingrese un numero: "))

while numero != 0:
    suma_total += numero
    cantidad += 1
    numero = float(input("Ingrese otro numero (o 0 para salir): "))

print("\n--- Resultados ---")
if cantidad > 0:
    promedio = suma_total / cantidad
    print(f"Cantidad de numeros ingresados: {cantidad}")
    print(f"Suma total: {suma_total}")
    print(f"Promedio: {promedio}")
else:
    print("No se ingresaron numeros validos para calcular estadisticas.")
