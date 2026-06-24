# 5- Tablas de multiplicar del 1 al 10
print("--- TODAS LAS TABLAS DE MULTIPLICAR ---")
for i in range(1, 11):
    print(f"\nTabla del {i}:")
    print("-" * 15)
    for j in range(1, 11):
        print(f"{i} x {j} = {i * j}")
