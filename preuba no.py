colores = ["rojo", "verde", "negro", "azul"]
#print(colores [0]) 

color_a_buscar = input("ingresar el color abuscar:").strip().lower()

posicion = None
for i, color in enumerate(colores, start=1):
    if color == color_a_buscar:
        posicion = i
        break

if posicion:
    print(posicion)
else:
    print("Color no encontrado")
