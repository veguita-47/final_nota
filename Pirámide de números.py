while True:
    numero = int(input("Ingresa el numero de filas para la piramide:"))
    if numero <= 0:
        print("Por favor ingrese un número entero positivo")
    else:
        break

for fil in range(1, numero + 1):
    for col in range(1, fil + 1):
        print(col, end=" ")
    print()