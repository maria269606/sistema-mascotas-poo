# Programa 1 - Programación Tradicional
# Sistema sencillo para registrar y mostrar los datos de una mascota.
# Aquí trabajo solo con variables y funciones, sin clases ni objetos.
# Autora: Juana Herlinda Mendoza Mendoza


def registrar_mascota():
    """Pide los datos de la mascota por teclado y los devuelve."""
    print("=== Registro de mascota ===")
    nombre = input("Nombre de la mascota: ").strip()
    especie = input("Especie (perro, gato, loro...): ").strip()

    # Valido la edad para que el programa no se caiga si escriben letras
    while True:
        edad_texto = input("Edad en años: ").strip()
        if edad_texto.isdigit():
            edad = int(edad_texto)
            break
        print("La edad debe ser un número entero, intenta otra vez.")

    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra los datos que se registraron, de forma ordenada."""
    print("\n--- Datos registrados ---")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    # pequeño detalle para que diga "año" o "años" según el caso
    texto_edad = "año" if edad == 1 else "años"
    print(f"Edad   : {edad} {texto_edad}")
    print("-------------------------")


# Parte principal: primero se registra y luego se muestra.
# Los datos viajan de una función a otra como valores sueltos.
nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
mostrar_mascota(nombre_mascota, especie_mascota, edad_mascota)
