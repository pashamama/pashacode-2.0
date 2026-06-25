CAPACIDAD_MAXIMA = 200


def solicitar_entero_positivo(mensaje):
    while True:
        try:
            valor = int(input(mensaje).strip())
            if valor > 0:
                return valor
            print("¡Error! La cantidad debe ser un número entero mayor a cero.")
        except ValueError:
            print("¡Error! Ingrese un número entero válido.")


def mostrar_menu():
    print("\n==================================")
    print(" MENÚ PRINCIPAL")
    print("==================================")
    print("1. Localidades disponibles")
    print("2. Vender localidades")
    print("3. Devolver localidades")
    print("4. Historial de ventas")
    print("5. Salir")
    print("==================================")


def mostrar_disponibles(localidades_disponibles):
    print(f"\n[INFO] Localidades actualmente disponibles: {localidades_disponibles}")


def vender_localidades(localidades_disponibles, ventas_netas):
    cantidad = solicitar_entero_positivo("Ingrese la cantidad de localidades a vender: ")
    if cantidad <= localidades_disponibles:
        localidades_disponibles -= cantidad
        ventas_netas += cantidad
        print(f"¡Venta exitosa! Se han vendido {cantidad} localidades.")
    else:
        print("¡Error! No hay suficientes localidades disponibles para esta venta.")
    return localidades_disponibles, ventas_netas


def devolver_localidades(localidades_disponibles, ventas_netas):
    cantidad = solicitar_entero_positivo("Ingrese la cantidad de localidades a devolver: ")
    if localidades_disponibles + cantidad <= CAPACIDAD_MAXIMA:
        localidades_disponibles += cantidad
        ventas_netas -= cantidad
        print(f"¡Devolución exitosa! Se han reincorporado {cantidad} localidades.")
    else:
        print(f"¡Error! No se puede devolver esa cantidad. Supera la capacidad máxima del teatro ({CAPACIDAD_MAXIMA}).")
    return localidades_disponibles, ventas_netas


def mostrar_historial(ventas_netas):
    print(f"\n[HISTORIAL] Total de ventas netas de la sesión: {ventas_netas} entradas.")


def main():
    localidades_disponibles = 200
    ventas_netas = 0

    print("¡Bienvenido al sistema de gestión de localidades del Teatro Municipal!")

    while True:
        mostrar_menu()
        try:
            opcion = int(input("Seleccione una opción (1-5): ").strip())
        except ValueError:
            print("¡Error de entrada! Por favor, introduzca únicamente caracteres numéricos en el menú.")
            continue

        if opcion == 1:
            mostrar_disponibles(localidades_disponibles)
        elif opcion == 2:
            localidades_disponibles, ventas_netas = vender_localidades(localidades_disponibles, ventas_netas)
        elif opcion == 3:
            localidades_disponibles, ventas_netas = devolver_localidades(localidades_disponibles, ventas_netas)
        elif opcion == 4:
            mostrar_historial(ventas_netas)
        elif opcion == 5:
            print("\nGracias por utilizar nuestro software, hasta la próxima.")
            break
        else:
            print("¡Error! Opción fuera de rango. Seleccione un número entre 1 y 5.")


if __name__ == "__main__":
    main()
