# rutina del gimnasio

from abc import ABC, abstractmethod


class Rutina(ABC):

    def __init__(self, codigo, nombre):
        self.__codigo = codigo
        self.__nombre = nombre
        self.__activa = True

    def getCodigo(self):
        return self.__codigo

    def getNombre(self):
        return self.__nombre

    def estaActiva(self):
        return self.__activa

    def desactivar(self):
        self.__activa = False

    @abstractmethod
    def mostrar(self):
        pass
