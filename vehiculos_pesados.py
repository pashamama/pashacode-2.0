UMBRAL_PESADO = 55


def solicitar_entero_positivo(mensaje):
    while True:
        try:
            valor = int(input(mensaje).strip())
            if valor > 0:
                return valor
            print("¡Entrada inválida! Debe ser un número entero positivo.")
        except ValueError:
            print("¡Entrada no válida! Por favor, ingresa un número entero.")


def solicitar_placa():
    while True:
        placa = input("Ingrese la placa vehicular: ").strip()
        if len(placa) >= 6 and " " not in placa:
            return placa
        print("Error de formato: la placa debe tener al menos 6 caracteres y no contener espacios.")


def clasificar_vehiculos(cantidad):
    pesados = 0
    ligeros = 0

    for i in range(cantidad):
        print(f"\n--- Registro del vehículo {i + 1} ---")
        solicitar_placa()
        capacidad = solicitar_entero_positivo("Ingrese la capacidad de carga (en toneladas): ")
        if capacidad > UMBRAL_PESADO:
            pesados += 1
        else:
            ligeros += 1

    return pesados, ligeros


def main():
    cantidad = solicitar_entero_positivo("Ingrese la cantidad de vehículos: ")
    pesados, ligeros = clasificar_vehiculos(cantidad)
    print(f"\nLa flota cuenta con {pesados} vehículos pesados y {ligeros} vehículos ligeros. ¡Ruta asignada!")


if __name__ == "__main__":
    main()
