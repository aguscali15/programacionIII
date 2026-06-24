# 1- Tabla de multiplicar
numero = int(input("Ingrese un número para ver su tabla de multiplicar: "))

print(f"\n--- Tabla del {numero} ---")
for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")