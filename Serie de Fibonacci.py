while True:
    n = int(input("Ingrese el número de términos:"))
    if n <= 0:
        print("Por favor ingrese un número entero positivo")
    else:
        break

a, b = 0, 1

for i in range(n):
    print(a)
    a, b = b, a + b