from operaciones2 import menu



peliculas = [

  {

    "nombre":"rocky 1",

    "año":1976,

    "categoria":"drama"

  },

  {

    "nombre":"titanic",

    "año":1998,

    "categoria":"romance"

  },

  {

    "nombre":"alien 2",

    "año":1986,

    "categoria":"terror"

  }



]



salir = False

while not salir:

  menu()

  try:

    opcion = int(input("Ingrese una opcion: "))

  except ValueError:

    print("Solo numeros")

  else:    

    if opcion == 1:
      

      nombre_pelicula_a_guardar = input("Ingrese la pelicula a guardar: ").strip().lower()

      año_pelicula_a_guardar = int(input("Ingrese el año de la pelicula: "))

      categoria_pelicula_a_guardar = input("Ingrese la categoria: ").strip().lower()



      #Crear el diccionario correctamente

      pelicula_dic = {

        "nombre": nombre_pelicula_a_guardar,

        "año": año_pelicula_a_guardar,

        "categoria": categoria_pelicula_a_guardar

      }



      peliculas.append(pelicula_dic)



      print("Pelicula guardada con exito")



    elif opcion == 2:      

      for posicion, pelicula in enumerate(peliculas):

        print(f"{posicion+1}) - {pelicula['nombre'].title()} {pelicula['año']} - {pelicula['categoria']}")



    elif opcion == 3:



      pelicula_a_buscar = input("Ingrese la pelicula a buscar: ").strip().lower()

      while pelicula_a_buscar == "":        

        print("No acepta vacios , intente nuevamente")

        pelicula_a_buscar = input("Ingrese la pelicula a buscar: ").strip().lower()



      pelicula_encontrada = False

      for posicion,pelicula in enumerate(peliculas):

        if pelicula_a_buscar == pelicula['nombre']:

          print("Encontrada")

          print(f"{posicion+1}) - {pelicula['nombre'].title()}")

          pelicula_encontrada = True

          nuevo_nombre = input("nuevo nombre: ").strip().lower()
          while nuevo_nombre == "":
            nuevo_nombre = input("no puede estar vacio: ").strip().lower()

          pelicula_actual = peliculas [posicion]
          pelicula_actual ["nombre"] = nuevo_nombre 

        print(f"ahora es {nuevo_nombre.title()}")
        break

        



      if not pelicula_encontrada:

        print("Sin coincidencias")

    elif opcion == 4:

      if not peliculas:

        print("Lista vacia")

        continue

        

      pelicula_a_editar = input("Pelicula a editar: ").strip().lower()

    

      if pelicula_a_editar in peliculas:

        posicion = peliculas.index(pelicula_a_editar)

        print(f"Editando: {pelicula_a_editar.title()}")

        

        nuevo_nombre_a_ingresar = input("Nuevo nombre: ").strip().lower()

        while nuevo_nombre_a_ingresar == "":

          nuevo_nombre_a_ingresar = input("No puede estar vacio, intente nuevamente, ingrese su nombre: ").strip().lower()

        

        peliculas[posicion] = nuevo_nombre_a_ingresar

        print(f"¡Ahora es {nuevo_nombre_a_ingresar.title()}!")

      else:

        print("Pelicula no encontrada")

    elif opcion == 5:

      if not peliculas:

        print("Lista vacia")

        continue#Vuelve arriba

      

      pelicula_a_eliminar = input("Ingrese el nombre de la pelicula que desea eliminar").strip().lower()

      pelicula_encontrada = False

      for pelicula in peliculas:

        if pelicula_a_eliminar == pelicula['nombre']:

          print(f"Eliminando: {pelicula_a_eliminar.title()}")

          peliculas.remove(pelicula_a_eliminar)

          print("Pelicula eliminada con exito")

          pelicula_encontrada = True

        

      if not pelicula_encontrada:

        print("Sin coincidencias para eliminar")



    elif opcion == 6:

      salir = True

    else:

      print("Opcion no controlada, intente nuevamente")