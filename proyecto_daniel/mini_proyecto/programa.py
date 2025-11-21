# programa.py

from mini_proyecto.interfaz import mostrar_menu, ejecutar_opcion

def main():
    while True:
        mostrar_menu()
        opcion = input("\nSeleccione una opción: ")

        if opcion == "0":
            print("\nGracias por usar el conversor. ¡Hasta luego!")
            break

        ejecutar_opcion(opcion)

if __name__ == "__main__":
    main()
