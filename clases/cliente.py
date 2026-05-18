# clase cliente

from clases.persona import Persona
from clases.interfaces import Registrable


class Cliente(Persona, Registrable):

    def __init__(self, codigo, nombre, edad):
        Persona.__init__(self, codigo, nombre)
        self.__edad = edad

    def getEdad(self):
        return self.__edad

    def mostrar(self):
        print("Cliente:", self.getCodigo(), self.getNombre(), "-", self.__edad, "años")

    def obtener_etiqueta(self):
        return "CLI-" + str(self.getCodigo())
