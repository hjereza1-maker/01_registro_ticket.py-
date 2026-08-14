class User:
    def __init__(self, id, nombre, email, rol):
        self.id = id
        self.nombre = nombre
        self.email = email
        self.rol = rol

    def __str__(self):
        return f"{self.nombre} ({self.rol})"


class Ticket:
    def __init__(
        self,
        id,
        titulo,
        categoria,
        prioridad,
        solicitante,
        tecnico=None
    ):
        self.id = id
        self.titulo = titulo
        self.categoria = categoria
        self.prioridad = prioridad
        self.solicitante = solicitante
        self.tecnico = tecnico
        self.status = "Open"

        self.comments = []
        self.history = []

    def cambiar_estado(self, nuevo_estado):
        self.status = nuevo_estado

    def agregar_comment(self, comment):
        self.comments.append(comment)

    def agregar_history(self, registro):
        self.history.append(registro)

    def __str__(self):
        return (
            f"Ticket #{self.id}: {self.titulo} "
            f"[{self.status}]"
        )


class Comment:
    def __init__(self, id, texto):
        self.id = id
        self.texto = texto

    def __str__(self):
        return f"Comentario #{self.id}: {self.texto}"


class History:
    def __init__(self, id, accion):
        self.id = id
        self.accion = accion

    def __str__(self):
        return f"Historial #{self.id}: {self.accion}"


class Article:
    def __init__(self, id, titulo, contenido, autor):
        self.id = id
        self.titulo = titulo
        self.contenido = contenido
        self.autor = autor

    def __str__(self):
        return f"Artículo #{self.id}: {self.titulo}"


def main():
    solicitante = User(
        1,
        "Ana López",
        "ana@email.com",
        "student"
    )

    tecnico = User(
        2,
        "Carlos Pérez",
        "carlos@email.com",
        "technician"
    )

    ticket = Ticket(
        101,
        "Computadora no enciende",
        "Hardware",
        "High",
        solicitante,
        tecnico
    )

    comentario = Comment(
        1,
        "Se revisará el equipo."
    )

    historial = History(
        1,
        "Ticket creado"
    )

    articulo = Article(
        1,
        "Cómo reiniciar el equipo",
        "Pasos básicos para reiniciar.",
        tecnico
    )

    ticket.agregar_comment(comentario)
    ticket.agregar_history(historial)

    print("=== MODELO HELPDESK ===")
    print(solicitante)
    print(tecnico)
    print(ticket)
    print(comentario)
    print(historial)
    print(articulo)


if __name__ == "__main__":
    main()