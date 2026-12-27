# Reto 1: control de los tres ejemplares de un libro
# Autor: SiTePica

# Datos iniciales: el libro empieza con 3 ejemplares disponibles
nombre_biblioteca = "Biblioteca los caminos"
libro = "Introducción a la informática"
copias = 3

print(f"Bienvenido a {nombre_biblioteca}")
# El menú se repite hasta que se elige la opción 0
while True:
        # La opción se lee como texto, por eso se compara con "1", "2"...
        opcion = input("Ingrese una opción (1: Prestar libro, 2: Devolver libro, 3: Cuantas copias hay, 0: Salir): ")
        if opcion == "1":
            # Solo se presta si queda algún ejemplar: así nunca se baja de 0
            if copias > 0:
                copias -= 1
                print(f"Libro prestado. Copias disponibles: {copias}")
            else:
                print("No hay copias disponibles para prestar.")
        elif opcion == "2":
            # Si ya están los 3 ejemplares no se puede devolver: así nunca se supera 3
            if copias >= 3:
                print("No se pueden devolver más copias de las que existen.")
            else:
                copias += 1
                print(f"Libro devuelto. Copias disponibles: {copias}")
        elif opcion == "3":
            # Consultar no modifica las existencias
            print(f"Hay {copias} copias disponibles del libro '{libro}'.")
        elif opcion == "0":
            print("Saliendo...")
            # Sale del bucle y termina el programa
            break
        else:
            # Cualquier otro texto avisa y vuelve al menú sin cambiar las existencias
            print("Ese valor no es válido. Por favor, ingrese una opción válida.")
