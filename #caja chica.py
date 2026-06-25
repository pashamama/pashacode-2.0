#caja chica
SALDO_MAXIMO =500000
balance_movimientos = 0
saldo_caja = 150000

print("Bienvenido al control de fondos de caja chica de la cafeteria universitaria")

activo = True
while activo:


    print("------------------------------------")
    print("OPERACIONES DE LA CAJA CHICA")
    print("-------------------------------------")
    print("1. ver saldo actual en la caja")
    print("2. registro egreso (gasto)")
    print("3. registro ingreso (reposición)")
    print("4. ver balance neto de movimientos")
    print("5. cerrar caja y salir")
    print("-------------------------------------")

    try:
        opcion_menu = int(input("seleccione una opción del menú: "))

        if opcion_menu == 1:
            print(f"\n[saldo actual] $ {saldo_caja} CLP")
        elif opcion_menu == 2:
            try:
                gasto = int(input("ingrese el monto del gasto a registrar: "))
                if gasto > 0:
                    if gasto <= saldo_caja:
                        saldo_caja -= gasto
                        balance_movimientos -= gasto
                        print(f"Egreso aprobado! gasto de ${gasto} efectuado.")
                    else:
                        print("¡rechazado! fondos insuficientes en la caja chica.")
                else:
                    print("¡error! ingrese un valor numerico entero valido.")
            except ValueError:
                print("¡error! ingrese un valor numerico entero valido.")
        elif opcion_menu == 3:
            try:
                reposicion = int(input("ingrese el monto de la reposición a ingresar: "))
                if reposicion > 0:
                    if saldo_caja + reposicion <= SALDO_MAXIMO:
                        saldo_caja += reposicion
                        balance_movimientos += reposicion
                        print(f"¡ingreso aprobado! se depositaron ${reposicion} en la caja.")
                    else:
                        print(f"¡rechazado! el monto de reposición excede el limite maximo permitido de ${SALDO_MAXIMO} CLP.")
                else:
                    print("¡error! el monto de reposicion debe ser mayor a 0.")
            except ValueError:
                print("¡error! ingrese un valor numerico entero valido.")
        elif opcion_menu == 4:
            print(f"\n[FLUJO NETO] El balance de movimientos de hoy es: $ {balance_movimientos} CLP")
        elif opcion_menu == 5:
            print("\nGracias por utilizar nuestro software, hasta la próxima.")
            activo = False
        else:
            print("¡Opción inválida! Por favor, ingrese un número del 1 al 5.")
    except ValueError:
        print("¡Error crítico de entrada! Solo se permiten opciones numéricas enteras.")


                