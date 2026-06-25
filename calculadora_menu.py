def calcular_operacion(tipo):
    try:
        a = float(input("Ingresa el primer número: "))
        b = float(input("Ingresa el segundo número: "))
    except ValueError:
        print("Entrada inválida: debes ingresar un número válido.")
        return

    if tipo == "suma":
        resultado = a + b
    elif tipo == "resta":
        resultado = a - b
    elif tipo == "multiplicación":
        resultado = a * b
    elif tipo == "división":
        if b == 0:
            print("Error: división por cero no permitida.")
            return
        resultado = a / b
    else:
        print("Operación desconocida.")
        return

    print(f"Resultado de la {tipo}: {resultado}")


salir = False
while not salir:
    try:
        print("\n=== Calculadora con menú ===")
        print("1. Suma")
        print("2. Resta")
        print("3. Multiplicación")
        print("4. División")
        print("5. Salir")

        opcion = input("Elige una opción (1-5): ").strip()

        if opcion == "1":
            calcular_operacion("suma")
        elif opcion == "2":
            calcular_operacion("resta")
        elif opcion == "3":
            calcular_operacion("multiplicación")
        elif opcion == "4":
            calcular_operacion("división")
        elif opcion == "5":
            print("Saliendo...")
            salir = True
        else:
            print("Opción no válida. Intente de nuevo.")
    except ValueError:
        print("Entrada inválida: debes ingresar un número válido.")
