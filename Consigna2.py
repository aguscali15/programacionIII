# 2- Contador de pares e impares
cantidad_numeros = 20
contador = 0
pares = 0
impares = 0
print(f"Ingrese {cantidad_numeros} numeros enteros:")

while contador < cantidad_numeros:
    num = int(input(f"Numero {contador + 1}: "))
    
    if num % 2 == 0:
        pares += 1
    else:
        impares += 1
        
    contador += 1
print("\n--- Resultados ---")
print(f"Cantidad de numeros pares: {pares}")
print(f"Cantidad de numeros impares: {impares}")