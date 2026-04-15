# Programa que muestra un menú interactivo
# Permite al usuario elegir entre distintas opciones
# y valida la entrada para evitar errores

def main():
    # Función principal del programa
    # Por ahora solo muestra un mensaje inicial
    print("Programa en construcción...")

# Programa que muestra un menú interactivo
# El proyecto se desarrolla por etapas para mostrar crecimiento en Python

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


def main():
    # Función principal del programa
    print("Programa en construcción...")

# Punto de entrada del programas
# Este bloque asegura que el programa se ejecute
# solo cuando el archivo se ejecuta directamente
# y no cuando se importa como módulo
if __name__ == "__main__":
    main()