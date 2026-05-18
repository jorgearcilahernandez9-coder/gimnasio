# rutina cardio

from clases.rutina import Rutina


class RutinaCardio(Rutina):

    def __init__(self, codigo, nombre, tiempo):
        Rutina.__init__(self, codigo, nombre)
        self.tiempo = tiempo

    def mostrar(self):
        print("[CARDIO]", self.getCodigo(), self.getNombre(), "-", self.tiempo, "min")
