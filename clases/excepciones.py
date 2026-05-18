# excepciones personalizadas

class ClienteNoExisteException(Exception):

    def __init__(self, mensaje):
        self.mensaje = mensaje


class RutinaNoDisponibleException(Exception):

    def __init__(self, mensaje):
        self.mensaje = mensaje
