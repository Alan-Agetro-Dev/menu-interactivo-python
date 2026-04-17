# Programa que muestra un menú interactivo
# Permite al usuario elegir entre distintas opciones
# y valida la entrada para evitar errores

def leer_entero(mensaje):
    """
    Solicita al usuario un número entero.
    Repite la petición hasta que el usuario ingrese un valor válido.
    """
    while True:
        texto = input(mensaje)
        try:
            return int(texto)
        except ValueError:
            print("Entrada no válida. Por favor ingresa un número entero.")

def mostrar_menu():
    """
    Muestra las opciones disponibles del programa.
    """
    print("\n--- Menú ---")
    print("1. Tabla de multiplicar")
    print("2. Pedir número positivo")
    print("3. Salir")


def tabla_multiplicar():
    """
    Muestra la tabla de multiplicar de un número ingresado por el usuario.
    """
    numero = leer_entero("Ingresa un número entero para ver su tabla: ")

    print(f"\nTabla del {numero}")
    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")


def main():
    # Función principal del programa
    mostrar_menu()

    # Se pide al usuario que elija una opción del menú
    opcion = leer_entero("Elige una opción: ")

    # Validación de la opción elegida
    if opcion == 1:
        print("Elegiste la opción 1: Tabla de multiplicar")
    elif opcion == 2:
        print("Elegiste la opción 2: Pedir número positivo")
    elif opcion == 3:
        print("Saliendo del programa...")
    else:
        print("Opción no válida. Intenta de nuevo.")

# Punto de entrada del programa
if __name__ == "__main__":
    main()