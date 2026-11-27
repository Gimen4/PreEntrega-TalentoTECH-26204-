# Lista de productos y Lista de Subproductos con detalles de cada producto
productos = [
    ["Lápiz", "Escritura", 1500],
    ["Resma de papel A4", "Papelería", 10000],
    ["Regla de plástico 30 cm", "Geometría", 500],
    ["Folio trasparente A4", "Organización", 2500]
]

while True:
  print("\n*** Menú de opciones ***\n")
  opcion = input("A - Agregar producto\nB - Buscar producto\nE - Eliminar producto\nM - Mostrar productos\nS - Salir\n\n").strip().upper()

  match opcion:
    case "A":
      nombre = input("Ingrese el nombre del producto: ").strip().capitalize()
      categoria = input("Ingrese la categoría del producto: ").strip().capitalize()

      # Validación de textos vacíos
      if nombre == "" or categoria == "":
        print("¡ERROR! El nombre y la categoría no pueden estar vacíos.")
        continue

      # Validación de duplicados 
      existe = False

      for prod in productos:
        if prod[0].lower() == nombre.lower():
          existe = True
          break

      if existe:
         print(f"¡ERROR! El producto '{nombre}' ya existe en el stock.")
         continue

      # Validación segura del precio con try-except
      try:
        precio = int(input("Ingrese el precio del producto: "))

        if precio <= 0:
           print("¡ERROR! El precio debe ser mayor a 0.")
        else:
           producto_especificaciones = [nombre, categoria, precio]
           productos.append(producto_especificaciones)
           print(f"¡El producto '{nombre}' se agregó correctamente al stock!")
      except ValueError:
         print("¡ERROR! Debe ingresar un número válido para el precio.")

    case "B":
      # Buscar producto por su nombre
      buscar_producto = input("Ingrese el nombre del producto a buscar: ").strip().lower()

      if buscar_producto == "":
        print("Debe ingresar un el producto a búsquar.")
        continue

      encontrados = False

      print("\n--- Resultados de búsqueda ---")
      for i in range(len(productos)):
        if buscar_producto in productos[i][0].lower():
          print(f"Posición {i} | Nombre: {productos[i][0]} | Categoría: {productos[i][1]} | Precio: ${productos[i][2]}")
          encontrados = True

        if not encontrados:
          print("No se encontraron productos que coincidan con la búsqueda.")

    case "E":
      # Eliminar producto de la lista por su posición.
      if len(productos) == 0:
        print("El stock está vacío. No hay productos para eliminar.")
        continue

      # Mostramos los productos primero para que el usuario vea las posiciones
      print("\n*** Productos actuales ***")
      for i in range(len(productos)):
        print(f"{i} - {productos[i][0]} (${productos[i][2]})")

      try:
        posicion = int(input("\nIngrese el número de posición del producto a eliminar: "))

        # Verificamos que la posición exista dentro del rango de la lista
        if 0 <= posicion < len(productos):
          eliminado = productos.pop(posicion)
          print(f"¡El producto '{eliminado[0]}' se eliminó con éxito!")
        else:
          print("¡ERROR! La posición ingresada no existe.")
      except ValueError:
          print("¡ERROR! Debe ingresar un número entero válido.")

    case "M":
      if len(productos) == 0:
        print("No hay productos cargados en el stock.")
      else:
        for i in range(len(productos)):
          print(f"Producto {i}: Nombre: {productos[i][0]} | Categoría: {productos[i][1]} | Precio: ${productos[i][2]}")

    case "S":
      print("Saliendo del programa. ¡Hasta luego!")
      break

    case _:
      print("Opción no válida. Por favor, elija A, B, E, M o S.")
