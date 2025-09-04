def menu():
    print("=== MENU PRINCIPAL CADENAS ===")
    print("\nElige una operación con cadenas: ")
    print("")
    print("1. Longitud de una cadena")
    print("2. Concatenación de dos cadenas")
    print("3. Potencia de una cadena")
    print("4. Inversa de una cadena")
    print("0. Volver al menú principal")

def funcion_modulo2():
    while True:
        menu()
        try:
            opcion = int(input("Ingresa el número de la opción: "))
        except ValueError:
            print("Opción no válida. Intenta de nuevo.")
            continue

        if opcion == 1:
            print("Elegiste: Longitud")
            cadena = input("Ingresa la cadena: ")
            print(f"Longitud |W| = {len(cadena)}")

        elif opcion == 2:
            print("Elegiste: Concatenación")
            cadena1 = input("Ingresa la primera cadena: ")
            cadena2 = input("Ingresa la segunda cadena: ")
            print(f"Concatenación = {cadena1 + cadena2}")

        elif opcion == 3:
            print("Elegiste: Potencia")
            cadena = input("Ingresa la cadena (v): ")
            try:
                n = int(input("Ingresa el exponente (^r)(entero >= 0): "))
                if n < 0:
                    print("El exponente debe ser mayor o igual a 0")
                else:
                    print(f"Potencia v^r = {cadena * n}")
            except ValueError:
                print("Debes ingresar un número entero.")

        elif opcion == 4:
            print("Elegiste: Inversa")
            cadena = input("Ingresa la cadena: ")
            print(f"Inversa = {cadena[::-1]}")

        elif opcion == 0:
            print("Volviendo al menú principal...")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")
