

def menu():
    print("=== MENU PRINCIPAL LENGUAJES ===")
    print("\nElige una operación con lenguajes: ")
    print("")
    print("1. Unión (L₁ ∪ L₂)")
    print("2. Intersección (L₁ ∩ L₂)")
    print("3. Diferencia (L₁ − L₂)")
    print("4. Concatenación (L₁ · L₂)")
    print("5. Potencia (Lⁿ)")
    print("6. Reflexión (Lᴿ)")
    print("7. Clausura de Kleene (L*)")
    print("8. Clausura Positiva (L⁺)")
    print("0. Volver al menú principal")
    print("USA ESPACIO O COMAS PARA INGRESAR LA INFORMACION")

def parse_language(prompt):
    raw = input(prompt).strip()
    for ch in "{}[]()":
        raw = raw.replace(ch, " ")
    raw = raw.replace(",", " ")
    tokens = [t for t in raw.split() if t]
    return set(tokens)

def concatenate_languages(L1, L2):
    """Concatena dos lenguajes: L1 · L2 = {xy | x ∈ L1, y ∈ L2}"""
    result = set()
    for s1 in L1:
        for s2 in L2:
            result.add(s1 + s2)
    return result

def power_language(L, n):
    """Calcula L^n (potencia de un lenguaje)"""
    if n == 0:
        return {""}  # La cadena vacía
    elif n == 1:
        return L
    else:
        result = L
        for _ in range(n - 1):
            result = concatenate_languages(result, L)
        return result

def reverse_language(L):
    """Reflexión de un lenguaje: invierte cada cadena"""
    return {s[::-1] for s in L}

def kleene_closure(L, max_n):
    """Clausura de Kleene: L* = ∪_{n=0}^{max_n} L^n"""
    result = set()
    
    # Para n = 0 (L^0 = {ε})
    result.add("")
    
    # Para n >= 1
    current_power = {""}
    for n in range(1, max_n + 1):
        new_power = set()
        for s1 in current_power:
            for s2 in L:
                new_string = s1 + s2
                new_power.add(new_string)
        result.update(new_power)
        current_power = new_power
    
    return result

def positive_closure(L, max_n):
    """Clausura positiva: L⁺ = ∪_{n=1}^{max_n} L^n (sin cadena vacía)"""
    result = set()
    
    # Para n = 1
    result.update(L)
    current_power = L
    
    # Para n >= 2
    for n in range(2, max_n + 1):
        new_power = set()
        for s1 in current_power:
            for s2 in L:
                new_string = s1 + s2
                new_power.add(new_string)
        result.update(new_power)
        current_power = new_power
    
    return result

def format_kleene_result(result):
    """Formatea el resultado de la clausura de Kleene mostrando '...' al final"""
    if not result:
        return "{} ..."
    
    # Convertimos a lista y ordenamos por longitud y alfabéticamente
    sorted_result = sorted(result, key=lambda x: (len(x), x))
    
    # Mostramos todos los elementos y añadimos "..." al final
    return "{" + ", ".join([f'"{s}"' for s in sorted_result]) + ", ...}"

def funcion_modulo3():
    while True:
        menu()
        try:
            opcion = int(input("Ingresa el número de la opción: "))
        except ValueError:
            print("Opción no válida. Intenta de nuevo.")
            continue

        if opcion == 1:
            print("Elegiste: Unión (L₁ ∪ L₂)")
            L1 = parse_language("Ingresa el primer lenguaje L1: ")
            L2 = parse_language("Ingresa el segundo lenguaje L2: ")
            print("Unión (L₁ ∪ L₂):", L1 | L2)

        elif opcion == 2:
            print("Elegiste: Intersección (L₁ ∩ L₂)")
            L1 = parse_language("Ingresa el primer lenguaje L1: ")
            L2 = parse_language("Ingresa el segundo lenguaje L2: ")
            print("Intersección (L₁ ∩ L₂):", L1 & L2)

        elif opcion == 3:
            print("Elegiste: Diferencia (L₁ − L₂)")
            L1 = parse_language("Ingresa el primer lenguaje L1: ")
            L2 = parse_language("Ingresa el segundo lenguaje L2: ")
            print("Diferencia (L₁ − L₂):", L1 - L2)

        elif opcion == 4:
            print("Elegiste: Concatenación (L₁ · L₂)")
            L1 = parse_language("Ingresa el primer lenguaje L1: ")
            L2 = parse_language("Ingresa el segundo lenguaje L2: ")
            result = concatenate_languages(L1, L2)
            print("Concatenación (L₁ · L₂):", result)

        elif opcion == 5:
            print("Elegiste: Potencia (Lⁿ)")
            L = parse_language("Ingresa el lenguaje L: ")
            try:
                n = int(input("Ingresa el exponente n (entero >= 0): "))
                if n < 0:
                    print("El exponente debe ser mayor o igual a 0")
                else:
                    result = power_language(L, n)
                    print(f"Potencia L^{n}:", result)
            except ValueError:
                print("Debes ingresar un número entero.")

        elif opcion == 6:
            print("Elegiste: Reflexión (Lᴿ)")
            L = parse_language("Ingresa el lenguaje L: ")
            result = reverse_language(L)
            print("Reflexión (Lᴿ):", result)

        elif opcion == 7:
            print("Elegiste: Clausura de Kleene (L*)")
            L = parse_language("Ingresa el lenguaje L: ")
            try:
                max_n = int(input("Ingresa el valor máximo de n para L^n: "))
                if max_n < 0:
                    print("El valor máximo de n debe ser mayor o igual a 0")
                else:
                    result = kleene_closure(L, max_n)
                    formatted_result = format_kleene_result(result)
                    print(f"Clausura de Kleene L* (hasta n={max_n}):", formatted_result)
            except ValueError:
                print("Debes ingresar un número entero.")

        elif opcion == 8:
            print("Elegiste: Clausura Positiva (L⁺)")
            L = parse_language("Ingresa el lenguaje L: ")
            try:
                max_n = int(input("Ingresa el valor máximo de n para L^n: "))
                if max_n < 1:
                    print("El valor máximo de n debe ser mayor o igual a 1")
                else:
                    result = positive_closure(L, max_n)
                    formatted_result = format_kleene_result(result)
                    print(f"Clausura Positiva L⁺ (hasta n={max_n}):", formatted_result)
            except ValueError:
                print("Debes ingresar un número entero.")

        elif opcion == 0:
            print("Volviendo al menú principal...")
            break
        else:
            print("Opción no válida. Intenta de nuevo.")