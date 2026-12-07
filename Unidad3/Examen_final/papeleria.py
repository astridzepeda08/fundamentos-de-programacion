""" PAPELERIA"""


class Producto:
    def __init__(self, nombre, precio, piezas):
        self.nombre = nombre
        self.precio = precio
        self.piezas = piezas

    def mostrar(self):
        print(f"{self.nombre}: ${self.precio}, quedan {self.piezas}")

    def vender(self, cantidad):
        if self.piezas >= cantidad:
            self.piezas -= cantidad
            total = self.precio * cantidad
            print(f"Total de la venta: ${total}")
        else:
            print("No hay suficientes")




cuadernos = Producto("cuadernos", 45, 10)
plumas = Producto("plumas", 12, 3)

cantidad = int(input("¿Cuántos cuadernos se vendieron? "))
cuadernos.vender(cantidad)

cantidad = int(input("¿Cuántas plumas se vendieron? "))
plumas.vender(cantidad)

cuadernos.mostrar()
plumas.mostrar()