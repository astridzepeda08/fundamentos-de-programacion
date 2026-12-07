"""veterinaria"""




class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def presentarse(self):
        print(f"Soy {self.nombre}, un {self.especie} de {self.edad} años.")

    def cumplir_anios(self):
        self.edad = self.edad + 1


variable = input("Ingrese el nombre de la primera mascota: ")
variable2 = input("Ingrese la especie de la primera mascota: ")
variable3 = int(input("Ingrese la edad de la primera mascota: "))

mascota = Mascota(variable, variable2, variable3)



variable4 = input("Ingrese el nombre de la segunda mascota: ")
variable5 = input("Ingrese la especie de la segunda mascota: ")
variable6 = int(input("Ingrese la edad de la segunda mascota: "))

mascota2 = Mascota(variable4, variable5, variable6)



mascota.cumplir_anios()

mascota.presentarse()
mascota2.presentarse()
