ALERTA_LIMITE = 30


def solicitar_entero_en_rango(mensaje, minimo, maximo):
    while True:
        try:
            valor = int(input(mensaje).strip())
            if minimo <= valor <= maximo:
                return valor
            print(f"¡Error de lectura! Ingresa un número entero válido dentro del rango térmico permitido ({minimo} a {maximo}).")
        except ValueError:
            print(f"¡Error de lectura! Ingresa un número entero válido dentro del rango térmico permitido ({minimo} a {maximo}).")


def solicitar_codigo_sensor():
    while True:
        codigo_sensor = input("Ingrese el código identificador del sensor: ").strip()
        if len(codigo_sensor) >= 5 and " " not in codigo_sensor:
            return codigo_sensor
        print("¡Código inválido! Debe tener al menos 5 caracteres y no contener espacios.")


def procesar_alertas(total_lecturas):
    alertas_altas = 0
    alertas_normales = 0

    for j in range(total_lecturas):
        print(f"\n--- Análisis de Sensor {j + 1} ---")
        solicitar_codigo_sensor()
        temp_actual = solicitar_entero_en_rango(
            "Ingrese la temperatura registrada (°C): ", -10, 50
        )

        if temp_actual > ALERTA_LIMITE:
            alertas_altas += 1
        else:
            alertas_normales += 1

    return alertas_altas, alertas_normales


def main():
    print("¡Bienvenido al sistema de análisis de temperaturas del invernadero!")
    while True:
        try:
            total_lecturas = int(input("¿Cuántas lecturas de sensores desea procesar?: ").strip())
            if total_lecturas > 0:
                break
            print("¡Cantidad inválida! Ingresa un entero positivo para continuar.")
        except ValueError:
            print("¡Cantidad inválida! Ingresa un entero positivo para continuar.")

    alertas_altas, alertas_normales = procesar_alertas(total_lecturas)
    print(f"\n¡El invernadero registró {alertas_altas} lecturas ALTAS y {alertas_normales} lecturas NORMALES! ¡Ajuste de ventilación ejecutado!")


if __name__ == "__main__":
    main()
