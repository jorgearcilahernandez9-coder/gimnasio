# composicion para el gimnasio

class Membresia:

    def __init__(self, tipo, precio):
        self.tipo = tipo
        self.precio = precio

    def descripcion(self):
        return self.tipo + " - $" + str(self.precio)
