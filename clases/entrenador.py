# clase entrenador

from clases.persona import Persona
from clases.interfaces import Registrable


class Entrenador(Persona, Registrable):

    def __init__(self, codigo, nombre, especialidad):
        Persona.__init__(self, codigo, nombre)
        self.__especialidad = especialidad

    def getEspecialidad(self):
        return self.__especialidad

    def mostrar(self):
        print("Entrenador:", self.getNombre(), "-", self.__especialidad)

    def obtener_etiqueta(self):
        return "ENT-" + str(self.getCodigo())
