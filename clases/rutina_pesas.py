# rutina de pesas

from clases.rutina import Rutina


class RutinaPesas(Rutina):

    def __init__(self, codigo, nombre, grupos):
        Rutina.__init__(self, codigo, nombre)
        self.grupos = grupos

    def mostrar(self):
        print("[PESAS]", self.getCodigo(), self.getNombre(), "-", self.grupos)
