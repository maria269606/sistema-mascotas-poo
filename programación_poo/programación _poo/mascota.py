#programacion_poo/mascota.py
#Define la clase Mascota con atributos basicos y metodos solicitados.


class Mascota:
    """Representa una mascota con nombre, especie y edad."""

    def __init__(self, nombre, especie, edad):
        # Atributos de la mascota
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra la informacion de la mascota de forma organizada."""
        print(f"Nombre: {self.nombre} | Especie: {self.especie} | Edad: {self.edad}")

    def hacer_sonido(self):
        """Muestra el sonido caracteristico segun la especie."""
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
