# interfaz sencilla

from abc import ABC, abstractmethod


class Registrable(ABC):

    @abstractmethod
    def obtener_etiqueta(self):
        pass
