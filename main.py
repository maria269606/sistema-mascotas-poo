class Mascota:

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre} | Especie: {self.especie} | Edad: {self.edad}")

    def hacer_sonido(self):
        especie_limpia = self.especie.strip().lower()
        if especie_limpia in ("perro", "canino"):
            sonido = "¡Guau, guau!"
        elif especie_limpia in ("gato", "felino"):
            sonido = "¡Miau!"
        elif especie_limpia in ("ave", "pajaro", "loro"):
            sonido = "¡Pio, pio!"
        else:
            sonido = "Emite un sonido."
        print(f"{self.nombre} ({self.especie}) dice: {sonido}")


def main():
    mascota1 = Mascota("Luna", "Perro", 3)
    mascota2 = Mascota("Locky", "Gato", 2)

    print("=== Mascota 1 ===")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    print("\n=== Mascota 2 ===")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


if __name__ == "__main__":
    main()
