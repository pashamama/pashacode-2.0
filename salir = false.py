salir = False
while not salir:
    try:
        print("\n=====Calculadora con menu=====")
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Dividir")
        print("5. Salir")

        try:
            opcion = input("Ingrese una opcion: ")
        except ValueError:
            print("Solo se permiten numeros, intente nuevamente")
        else:
            if opcion == 1:
                try:
                    numero1 = int(input("Ingrese el primer numero"))
                    numero2 = int(input("Ingrese el segundo numero"))
                except ValueError:
                    print("Error al ingresar los numeros, intente nuevamente")
                else:
                    resultado = numero1 + numero2
                    print(f"El resultado de la suma es: {resultado}")

            elif opcion == 2:
                try:
                    numero1 = int(input("Ingrese el primer numero"))
                    numero2 = int(input("Ingrese el segundo numero"))
                except ValueError:
                    print("Error al ingresar los numeros, intente nuevamente")
                else:
                    resultado = numero1 - numero2
                    print(f"El resultado de la resta es: {resultado}")

            elif opcion == 3:
                try:
                    numero1 = int(input("Ingrese el primer numero"))
                    numero2 = int(input("Ingrese el segundo numero"))
                except ValueError:
                    print("Error al ingresar los numeros, intente nuevamente")
                else:
                    resultado = numero1 * numero2
                    print(f"El resultado de su multiplicacion es: {resultado}")

            elif opcion == 4:
                try:
                    numero1 = int(input("Ingrese el primer numero"))
                    numero2 = int(input("Ingrese el segundo numero"))
                except ValueError:
                    print("Error al ingresar los numeros, intente nuevamente")
                else:
                    resultado = numero1 / numero2
                    print(f"El resultado de la division es: {resultado}")

                else:
                    print("opcion no controlada, intente nuevamente")