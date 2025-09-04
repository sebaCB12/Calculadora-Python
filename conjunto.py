# -*- coding: utf-8 -*-

def menu():
    print("=== MENU PRINCIPAL CONJUNTOS ===")
    print("\nElige una operación: ")
    print("")
    print("1. Pertenencia (¿dato ∈ A?)")
    print("2. Unión")
    print("3. Intersección")
    print("4. Complemento")
    print("5. Diferencia Absoluta")
    print("6. Diferencia Simétrica")
    print("0. Volver al menú principal")
    print("USA ESPACIO O COMAS PARA INGRESAR LA INFORMACION")

def parse_set(prompt):
    raw = input(prompt).strip()
    for ch in "{}[]()":
        raw = raw.replace(ch, " ")
    raw = raw.replace(",", " ")
    tokens = [t for t in raw.split() if t]
    
    return set(tokens)

def funcion_modulo1():
    while True:
        menu()
        try:
            opcion = int(input("Ingresa el número de la opción: "))
        except ValueError:
            print("Opción no válida. Intenta de nuevo.")
            continue

        if opcion == 1:
            print("Elegiste: Pertenencia (¿dato ∈ A?)")
            A = parse_set("Ingresa el conjunto A (usa espacios o comas): ")
            dato = input("Ingresa el dato a verificar: ").strip()
            if dato in A:
                print(f"✅ {dato} ∈ A  →  El dato pertenece al conjunto A")
            else:
                print(f"❌ {dato} ∉ A  →  El dato NO pertenece al conjunto A")

        elif opcion == 2:
            print("Elegiste: Unión")
            A = parse_set("Ingresa el primer conjunto: ")
            B = parse_set("Ingresa el segundo conjunto: ")
            print("Unión (A ∪ B):", A | B)

        elif opcion == 3:
            print("Elegiste: Intersección")
            A = parse_set("Ingresa el primer conjunto: ")
            B = parse_set("Ingresa el segundo conjunto: ")
            print("Intersección (A ∩ B):", A & B)

        elif opcion == 4:
            print("Elegiste: Complemento")
            U = parse_set("Ingresa el conjunto universal U: ")
            A = parse_set("Ingresa el subconjunto A: ")
            print("Complemento (U − A):", U - A)

        elif opcion == 5:
            print("Elegiste: Diferencia Absoluta")
            A = parse_set("Ingresa el primer conjunto A: ")
            B = parse_set("Ingresa el segundo conjunto B: ")
            print("Diferencia (A − B):", A - B)

        elif opcion == 6:
            print("Elegiste: Diferencia Simétrica")
            A = parse_set("Ingresa el primer conjunto A: ")
            B = parse_set("Ingresa el segundo conjunto B: ")
            print("Diferencia simétrica (A △ B):", A ^ B)

        elif opcion == 0:
            print("Volviendo al menú principal...")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")
