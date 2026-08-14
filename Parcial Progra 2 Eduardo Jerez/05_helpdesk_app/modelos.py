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
            f"{self.nombre} "
            f"({self.email}) - Rol: {self.rol}"
        )


class Ticket:
    def __init__(
        self,
        id,
        titulo,
        categoria,
        prioridad,
        solicitante
    ):
        self.id = id
        self.titulo = titulo
        self.categoria = categoria
        self.prioridad = prioridad
        self.solicitante = solicitante
        self.tecnico = None
        self._status = "Open"

    def __str__(self):
        if self.tecnico is None:
            tecnico = "Sin asignar"
        else:
            tecnico = self.tecnico.nombre

        return (
            f"Ticket #{self.id} | "
            f"{self.titulo} | "
            f"Categoría: {self.categoria} | "
            f"Prioridad: {self.prioridad} | "
            f"Solicitante: {self.solicitante.nombre} | "
            f"Técnico: {tecnico} | "
            f"Estado: {self._status}"
        )

    def asignar_tecnico(self, tecnico):
        if tecnico.rol.lower() != "technician":
            raise ValueError(
                "El usuario debe tener rol technician."
            )

        self.tecnico = tecnico

    def cambiar_estado(self, nuevo_estado):
        if nuevo_estado not in ESTADOS_VALIDOS:
            raise ValueError(
                f"Estado no permitido: {nuevo_estado}"
            )

        self._status = nuevo_estado