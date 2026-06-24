# Desafio: Simulador de Cajero
saldo = 100000
opcion = 0

while opcion != 4:
    print("\n==============================")
    print("   CAJERO AUTOMATICO - MENU   ")
    print("==============================")
    print("1. Ver saldo")
    print("2. Depositar")
    print("3. Extraer")
    print("4. Salir")
    print("==============================")
    
    opcion = int(input("Seleccione una opcion: "))
    
    if opcion == 1:
        print(f"\nSu saldo actual es: ${saldo}")
        
    elif opcion == 2:
        deposito = float(input("\nIngrese el monto a depositar: $"))
        if deposito > 0:
            saldo += deposito
            print(f"¡Deposito exitoso! Nuevo saldo: ${saldo}")
        else:
            print("Monto invalido. El deposito debe ser mayor a 0.")
            print("Porfavor vuelva a ingresar el monto")
            
    elif opcion == 3:
        extraccion = float(input("\nIngrese el monto a extraer: $"))
        if extraccion > saldo:
            print("Error: Fondos insuficientes.")
        elif extraccion <= 0:
            print("Monto invalido. La extracción debe ser mayor a 0.")
            print("Porfavor vuelva a ingresar el monto")
        else:
            saldo -= extraccion
            print(f"¡Extraccion exitosa! Retire su dinero. Su nuevo saldo es: ${saldo}")
            
    elif opcion == 4:
        print("\nGracias por utilizar nuestros servicios. ¡Hasta luego!")
        
    else:
        print("\nOpcion invalida. Por favor, elija una opción del 1 al 4.")