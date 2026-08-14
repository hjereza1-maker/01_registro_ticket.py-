from modelos import Usuario
from servicios import (
    registrar_ticket,
    listar_tickets,
    buscar_ticket,
    asignar_tecnico,
    cambiar_estado
)


def mostrar_menu():
    print("\n=== HELPDESK EDU ===")
    print("1. Registrar ticket")
    print("2. Listar tickets")
    print("3. Buscar ticket")
    print("4. Asignar técnico")
    print("5. Cambiar estado")
    print("6. Salir")


def crear_usuario():
    print("\n=== CREAR SOLICITANTE ===")

    try:
        id_usuario = int(input("ID: "))
    except ValueError:
        print("Error: el ID debe ser un número.")
        return None

    nombre = input("Nombre: ").strip()
    email = input("Email: ").strip()

    if not nombre or not email:
        print("Error: nombre y email son obligatorios.")
        return None

    return Usuario(
        id_usuario,
        nombre,
        email,
        "student"
    )


def crear_tecnico():
    print("\n=== CREAR TÉCNICO ===")

    try:
        id_usuario = int(input("ID: "))
    except ValueError:
        print("Error: el ID debe ser un número.")
        return None

    nombre = input("Nombre: ").strip()
    email = input("Email: ").strip()

    if not nombre or not email:
        print("Error: nombre y email son obligatorios.")
        return None

    return Usuario(
        id_usuario,
        nombre,
        email,
        "technician"
    )


def menu_registrar(solicitante):
    if solicitante is None:
        print("Primero debe existir un solicitante.")
        return

    print("\n=== REGISTRAR TICKET ===")

    try:
        id_ticket = int(input("ID del ticket: "))
    except ValueError:
        print("Error: el ID debe ser un número.")
        return

    titulo = input("Título: ").strip()
    categoria = input("Categoría: ").strip()
    prioridad = input("Prioridad: ").strip()

    if not titulo or not categoria or not prioridad:
        print("Error: no puede dejar campos vacíos.")
        return

    try:
        ticket = registrar_ticket(
            id_ticket,
            titulo,
            categoria,
            prioridad,
            solicitante
        )

        print("Ticket registrado correctamente.")
        print(ticket)

    except ValueError as error:
        print(f"Error: {error}")


def menu_listar():
    print("\n=== TICKETS ===")

    lista = listar_tickets()

    if not lista:
        print("No hay tickets registrados.")
        return

    for ticket in lista:
        print(ticket)


def pedir_ticket():
    try:
        id_ticket = int(input("ID del ticket: "))
    except ValueError:
        print("Error: debe ingresar un número.")
        return None

    ticket = buscar_ticket(id_ticket)

    if ticket is None:
        print("Ticket no encontrado.")

    return ticket


def menu_buscar():
    print("\n=== BUSCAR TICKET ===")

    ticket = pedir_ticket()

    if ticket is not None:
        print(ticket)


def menu_asignar(tecnico):
    print("\n=== ASIGNAR TÉCNICO ===")

    ticket = pedir_ticket()

    if ticket is None:
        return

    try:
        asignar_tecnico(ticket, tecnico)
        print("Técnico asignado correctamente.")
        print(ticket)

    except ValueError as error:
        print(f"Error: {error}")


def menu_cambiar_estado():
    print("\n=== CAMBIAR ESTADO ===")

    ticket = pedir_ticket()

    if ticket is None:
        return

    print(
        "Estados: Open, In Progress, "
        "Resolved, Closed, Cancelled"
    )

    nuevo_estado = input(
        "Nuevo estado: "
    ).strip()

    try:
        cambiar_estado(ticket, nuevo_estado)
        print("Estado actualizado correctamente.")
        print(ticket)

    except ValueError as error:
        print(f"Error: {error}")


def main():
    print("=== INICIO HELPDESK EDU ===")

    print("\nPrimero crearemos al solicitante.")
    solicitante = crear_usuario()

    if solicitante is None:
        print("No se pudo crear el solicitante.")
        return

    print("\nAhora crearemos al técnico.")
    tecnico = crear_tecnico()

    if tecnico is None:
        print("No se pudo crear el técnico.")
        return

    while True:
        mostrar_menu()

        opcion = input(
            "Seleccione una opción: "
        ).strip()

        if opcion == "1":
            menu_registrar(solicitante)

        elif opcion == "2":
            menu_listar()

        elif opcion == "3":
            menu_buscar()

        elif opcion == "4":
            menu_asignar(tecnico)

        elif opcion == "5":
            menu_cambiar_estado()

        elif opcion == "6":
            print("Programa finalizado.")
            break

        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()