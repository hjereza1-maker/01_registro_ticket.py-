from modelos import Ticket


tickets = []


def registrar_ticket(
    id,
    titulo,
    categoria,
    prioridad,
    solicitante
):
    for ticket in tickets:
        if ticket.id == id:
            raise ValueError(
                "Ya existe un ticket con ese ID."
            )

    nuevo_ticket = Ticket(
        id,
        titulo,
        categoria,
        prioridad,
        solicitante
    )

    tickets.append(nuevo_ticket)

    return nuevo_ticket


def listar_tickets():
    return tickets


def buscar_ticket(id):
    for ticket in tickets:
        if ticket.id == id:
            return ticket

    return None


def asignar_tecnico(ticket, tecnico):
    ticket.asignar_tecnico(tecnico)


def cambiar_estado(ticket, nuevo_estado):
    ticket.cambiar_estado(nuevo_estado)