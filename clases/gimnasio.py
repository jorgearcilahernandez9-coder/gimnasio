# clase principal del sistema

from clases.membresia import Membresia
from clases.registro import Registro
from clases.excepciones import (
    ClienteNoExisteException,
    RutinaNoDisponibleException,
)


class Gimnasio:

    MAX_RUTINAS = 3

    def __init__(self, nombre, tipo_membresia, precio):
        self.__nombre = nombre
        self.__membresia = Membresia(tipo_membresia, precio)
        self.__clientes = []
        self.__entrenadores = []
        self.__rutinas = []
        self.__registros = []

    def registrar_cliente(self, cliente):
        self.__clientes.append(cliente)

    def registrar_entrenador(self, entrenador):
        self.__entrenadores.append(entrenador)

    def agregar_rutina(self, rutina):
        self.__rutinas.append(rutina)

    def buscar_cliente(self, codigo):
        for c in self.__clientes:
            if c.getCodigo() == codigo:
                return c
        return None

    def buscar_rutina(self, codigo):
        for r in self.__rutinas:
            if r.getCodigo() == codigo:
                return r
        return None

    def asignar_rutina(self, codigo_cliente, codigo_rutina, fecha):
        cliente = self.buscar_cliente(codigo_cliente)

        if cliente is None:
            raise ClienteNoExisteException("Cliente no encontrado")

        rutina = self.buscar_rutina(codigo_rutina)

        if rutina is None:
            raise RutinaNoDisponibleException("Rutina no encontrada")

        contador = 0

        for r in self.__registros:
            if codigo_cliente in r._Registro__cliente:
                contador += 1

        if contador >= self.MAX_RUTINAS:
            print("El cliente ya tiene muchas rutinas")
            return

        nuevo = Registro(cliente.getNombre(), rutina.getNombre(), fecha)
        self.__registros.append(nuevo)

        print("Rutina asignada correctamente")

    def mostrar_clientes(self):
        for c in self.__clientes:
            c.mostrar()

    def mostrar_rutinas(self):
        for r in self.__rutinas:
            r.mostrar()

    def mostrar_registros(self):
        for r in self.__registros:
            r.mostrar()

    def info(self):
        print("Gimnasio:", self.__nombre)
        print("Membresia:", self.__membresia.descripcion())
