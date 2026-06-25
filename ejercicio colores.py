colores = ["rojo", "verde", "negro", "azul"]

color_a_buscar = input("ingresar el color a buscar: ").strip().lower()

posicion = None
for indice,color in enumerate(colores):
    if color_a_buscar == color:
        posicion = indice + 1
        break

if posicion is not None:
    print(f"{posicion}. {color}")
else:
    print("Color no encontrado")

lista = ["rojo", "verde", "negro", "azul"]
lista.append(colores)

for elemento in lista:
      print(elemento)
               
        
