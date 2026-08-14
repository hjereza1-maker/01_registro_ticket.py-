ESTADOS_VALIDOS = [
    "Open",
    "In Progress",
    "Resolved",
    "Closed",
    "Cancelled"
]


class Usuario:
    def __init__(self, id, nombre, email, rol):
        self.id = id
        self.nombre = nombre
        self.email = email
        self.rol = rol

    def __str__(self):
        return (
            f"Usuario ID: {self.id} | "
            f"Nombre: {self.nombre} | "
            f"Email: {self.email} | "
            f"Rol: {self.rol}"
        )


class Ticket:
    def __init__(
        self,
        id,
        titulo,
        categoria,
        prioridad,
        solicitante,
        tecnico=None,
        estado="Open"
    ):
        self.id = id
        self.titulo = titulo
        self.categoria = categoria
        self.prioridad = prioridad
        self.solicitante = solicitante
        self.tecnico = tecnico

        if estado not in ESTADOS_VALIDOS:
            raise ValueError("Estado no válido.")

        self._status = estado

    def __str__(self):
        tecnico_nombre = (
            self.tecnico.nombre
            if self.tecnico is not None
            else "Sin asignar"
        )

        return (
            f"Ticket #{self.id} | "
            f"Título: {self.titulo} | "
            f"Categoría: {self.categoria} | "
            f"Prioridad: {self.prioridad} | "
            f"Solicitante: {self.solicitante.nombre} | "
            f"Técnico: {tecnico_nombre} | "
            f"Estado: {self._status}"
        )

    def cambiar_estado(self, nuevo_estado):
        if nuevo_estado not in ESTADOS_VALIDOS:
            raise ValueError(
                f"Estado no permitido: {nuevo_estado}"
            )

        self._status = nuevo_estado

    def asignar_tecnico(self, tecnico):
        if tecnico.rol.lower() != "technician":
            raise ValueError(
                "El usuario asignado debe tener rol technician."
            )

        self.tecnico = tecnico


def main():
    # Crear dos usuarios
    solicitante = Usuario(
        1,
        "Ana López",
        "ana@email.com",
        "student"
    )

    tecnico = Usuario(
        2,
        "Carlos Pérez",
        "carlos@email.com",
        "technician"
    )

    # Crear tres tickets
    tickets = [
        Ticket(
            101,
            "Computadora no enciende",
            "Hardware",
            "High",
            solicitante
        ),
        Ticket(
            102,
            "Problema con Internet",
            "Network",
            "Critical",
            solicitante
        ),
        Ticket(
            103,
            "Error en programa",
            "Software",
            "Medium",
            solicitante
        )
    ]

    print("=== USUARIOS ===")
    print(solicitante)
    print(tecnico)

    print("\n=== TICKETS INICIALES ===")

    for ticket in tickets:
        print(ticket)

    print("\n=== PRUEBA MÍNIMA ===")

    # Asignar técnico
    tickets[0].asignar_tecnico(tecnico)
    print("\nTécnico asignado:")
    print(tickets[0])

    # Cambiar estado
    tickets[0].cambiar_estado("In Progress")
    print("\nEstado cambiado a In Progress:")
    print(tickets[0])

    # Probar estado no permitido
    try:
        tickets[0].cambiar_estado("Pending")
    except ValueError as error:
        print("\nIntento de estado no permitido:")
        print(f"Error controlado: {error}")


if __name__ == "__main__":
    main()