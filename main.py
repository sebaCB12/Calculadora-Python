# -*- coding: utf-8 -*-

import cadena
import conjunto
import lenguaje

def mostrar_menu():
    print("""
    +----------------------------+
    |     CALCULADORA FORMAL     |
    +----------------------------+
    | [7] [8] [9]   [ / ]        |
    | [4] [5] [6]   [ * ]        |
    | [1] [2] [3]   [ - ]        |
    | [0] [ . ] [ = ] [ + ]      |
    +----------------------------+
    """)

    print("=== MENU PRINCIPAL ===")
    print("1. CONJUNTO")
    print("2. CADENA")
    print("3. LENGUAJE")
    print("4. Salir")
    print("======================")

def main():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opcion (1-4): ")
        
        if opcion == "1":
            conjunto.funcion_modulo1()
        elif opcion == "2":
            cadena.funcion_modulo2()
        elif opcion == "3":
            lenguaje.funcion_modulo3()
        elif opcion == "4":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")
        
        input("\nPresiona Enter para continuar...")

if __name__ == "__main__":
    main()