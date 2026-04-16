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



def main():
    # Función principal del programa
    mostrar_menu()

# Punto de entrada del programa
if __name__ == "__main__":
    main()