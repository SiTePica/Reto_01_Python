nombre_biblioteca = "Biblioteca los caminos"
libro = "Introducción a la informática"
copias = 3

print(f"Bienvenido a {nombre_biblioteca}")
while True:
        opcion = input("Ingrese una opción (1: Prestar libro, 2: Devolver libro, 3: Cuantas copias hay, 0: Salir): ")
        if opcion == "1":
            if copias > 0:
                copias -= 1
                print(f"Libro prestado. Copias disponibles: {copias}")
            else:
                print("No hay copias disponibles para prestar.")
        elif opcion == "2":
            if copias >= 3:
                print("No se pueden devolver más copias de las que existen.")
            else:
                copias += 1
                print(f"Libro devuelto. Copias disponibles: {copias}")
        elif opcion == "3":
            print(f"Hay {copias} copias disponibles del libro '{libro}'.")
        elif opcion == "0":
            print("Saliendo...")
            break
        else:
            print("Ese valor no es válido. Por favor, ingrese una opción válida.")
