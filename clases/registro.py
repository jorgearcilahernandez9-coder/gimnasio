# registro de rutinas

class Registro:

    def __init__(self, cliente, rutina, fecha):
        self.__cliente = cliente
        self.__rutina = rutina
        self.__fecha = fecha

    def mostrar(self):
        print(self.__fecha, "-", self.__cliente, "realizo", self.__rutina)
