# Programa principal de gestion de mascotas
# Programacion Orientada a Objetos
# Importar la clase Mascota
from mascota import Mascota

# Solicitar los datos de la primera mascota
print("=== REGISTRO DE LA PRIMERA MASCOTA ===")
nombre1 = input("Ingrese el nombre: ")
especie1 = input("Ingrese la especie: ")
edad1 = int(input("Ingrese la edad: "))

# Crear el primer objeto
mascota1 = Mascota(nombre1, especie1, edad1)

# Solicitar los datos de la segunda mascota
print("\n=== REGISTRO DE LA SEGUNDA MASCOTA ===")
nombre2 = input("Ingrese el nombre: ")
especie2 = input("Ingrese la especie: ")
edad2 = int(input("Ingrese la edad: "))

# Crear el segundo objeto
mascota2 = Mascota(nombre2, especie2, edad2)

# Mostrar informacion de las mascotas
print("\n===== LISTA DE MASCOTAS =====")

mascota1.mostrar_informacion()
mascota1.hacer_sonido()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()