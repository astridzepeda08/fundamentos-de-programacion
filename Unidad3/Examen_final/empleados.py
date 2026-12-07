"""EMPLEADOS DE UN RESTAURANTE"""

class Empleado:
    def __init__(self, nombre, sueldo):
        self.nombre = nombre
        self.sueldo = sueldo

    def presentarse(self):
        print(f"Hola, soy {self.nombre} y gano ${self.sueldo}")


class Cocinero(Empleado):
    def __init__(self, nombre, sueldo, especialidad):
        super().__init__(nombre, sueldo)
        self.especialidad = especialidad

    def cocinar(self):
        print(f"{self.nombre} prepara {self.especialidad}")


class Cajero(Empleado):
    def __init__(self, nombre, sueldo, numero_caja):
        super().__init__(nombre, sueldo)
        self.numero_caja = numero_caja

    def cobrar(self, monto):
        print(f"{self.nombre} cobró ${monto} en la caja {self.numero_caja}")


# Prueba
luis = Cocinero("Luis", 8000, "chilaquiles")
ana = Cajero("Ana", 7000, 2)

luis.presentarse()
luis.cocinar()
ana.presentarse()
ana.cobrar(250)