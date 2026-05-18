# proyecto final programacion 1
# sistema sencillo de gimnasio

from clases.cliente import Cliente
from clases.entrenador import Entrenador
from clases.rutina_pesas import RutinaPesas
from clases.rutina_cardio import RutinaCardio
from clases.gimnasio import Gimnasio
from clases.excepciones import (
    ClienteNoExisteException,
    RutinaNoDisponibleException,
)


def cargar_datos(gim):

    gim.registrar_cliente(Cliente(1, "Laura Gomez", 20))
    gim.registrar_cliente(Cliente(2, "Andres Ruiz", 22))

    gim.registrar_entrenador(
        Entrenador(10, "Carlos Perez", "pesas")
    )

    gim.agregar_rutina(
        RutinaPesas("R1", "Pierna y gluteo", "pierna")
    )

    gim.agregar_rutina(
        RutinaCardio("R2", "Cardio basico", 30)
    )


def menu():
    print()
    print("1. Ver clientes")
    print("2. Ver rutinas")
    print("3. Asignar rutina")
    print("4. Ver registros")
    print("5. Salir")


gimnasio = Gimnasio("Power Gym", "Premium", 120000)

cargar_datos(gimnasio)

while True:

    menu()

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        gimnasio.mostrar_clientes()

    elif opcion == "2":
        gimnasio.mostrar_rutinas()

    elif opcion == "3":

        try:
            codigo_cliente = int(input("Codigo cliente: "))
            codigo_rutina = input("Codigo rutina: ")
            fecha = input("Fecha: ")

            gimnasio.asignar_rutina(
                codigo_cliente,
                codigo_rutina,
                fecha
            )

        except ClienteNoExisteException as e:
            print(e.mensaje)

        except RutinaNoDisponibleException as e:
            print(e.mensaje)

    elif opcion == "4":
        gimnasio.mostrar_registros()

    elif opcion == "5":
        print("Programa finalizado")
        break

    else:
        print("Opcion no valida")
