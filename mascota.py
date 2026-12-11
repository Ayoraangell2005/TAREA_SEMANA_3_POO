class Mascota:

    # Constructor de la clase
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad, "años")

    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print("¡Guau guau!")
        elif self.especie.lower() == "gato":
            print("¡Miau miau!")
        else:
            print("La mascota hace un sonido.")