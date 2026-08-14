tickets = []

CATEGORIAS_VALIDAS = [
    "General",
    "Hardware",
    "Software",
    "Network"
]

PRIORIDADES_VALIDAS = [
    "Low",
    "Medium",
    "High",
    "Critical"
]


def normalizar_opcion(valor, opciones):
    valor = valor.strip().lower()

    for opcion in opciones:
        if valor == opcion.lower():
            return opcion

    return None


def pedir_opcion():
    print("\n=== MENÚ HELPDESK ===")
    print("1. Registrar ticket")
    print("2. Listar tickets")
    print("3. Buscar por solicitante")
    print("4. Mostrar resumen")
    print("5. Salir")

    return input("Seleccione una opción: ").strip()


def registrar_ticket():
    print("\n=== REGISTRAR TICKET ===")

    try:
        numero = int(input("Número de ticket: ").strip())
    except ValueError:
        print("Error: debe ingresar un número entero.")
        return

    # Evitar números de ticket repetidos
    for ticket in tickets:
        if ticket["numero"] == numero:
            print("Error: ya existe un ticket con ese número.")
            return

    solicitante = input("Solicitante: ").strip()
    titulo = input("Título: ").strip()
    descripcion = input("Descripción: ").strip()

    categoria = input(
        "Categoría (General, Hardware, Software, Network): "
    ).strip()

    prioridad = input(
        "Prioridad (Low, Medium, High, Critical): "
    ).strip()

    # Validar campos obligatorios
    if (
        not solicitante
        or not titulo
        or not descripcion
        or not categoria
        or not prioridad
    ):
        print("Error: ningún campo obligatorio puede quedar vacío.")
        return

    categoria = normalizar_opcion(
        categoria,
        CATEGORIAS_VALIDAS
    )

    if categoria is None:
        print("Error: categoría inválida.")
        return

    prioridad = normalizar_opcion(
        prioridad,
        PRIORIDADES_VALIDAS
    )

    if prioridad is None:
        print("Error: prioridad inválida.")
        return

    ticket = {
        "numero": numero,
        "solicitante": solicitante,
        "titulo": titulo,
        "descripcion": descripcion,
        "categoria": categoria,
        "prioridad": prioridad,
        "status": "Open"
    }

    tickets.append(ticket)

    print("\nTicket registrado correctamente.")
    print(f"Ticket #{numero} - {titulo}")


def listar_tickets():
    print("\n=== LISTA DE TICKETS ===")

    if not tickets:
        print("No hay tickets registrados.")
        return

    for ticket in tickets:
        print("------------------------------")
        print(f"Número: {ticket['numero']}")
        print(f"Solicitante: {ticket['solicitante']}")
        print(f"Título: {ticket['titulo']}")
        print(f"Categoría: {ticket['categoria']}")
        print(f"Prioridad: {ticket['prioridad']}")
        print(f"Status: {ticket['status']}")

    print("------------------------------")


def buscar_por_solicitante():
    print("\n=== BUSCAR POR SOLICITANTE ===")

    nombre = input(
        "Ingrese el nombre del solicitante: "
    ).strip()

    if not nombre:
        print("Error: debe ingresar un nombre.")
        return

    encontrados = []

    for ticket in tickets:
        if nombre.lower() in ticket["solicitante"].lower():
            encontrados.append(ticket)

    if not encontrados:
        print("No se encontraron tickets para ese solicitante.")
        return

    print("\nTickets encontrados:")

    for ticket in encontrados:
        print("------------------------------")
        print(f"Número: {ticket['numero']}")
        print(f"Solicitante: {ticket['solicitante']}")
        print(f"Título: {ticket['titulo']}")
        print(f"Prioridad: {ticket['prioridad']}")
        print(f"Status: {ticket['status']}")

    print("------------------------------")


def mostrar_resumen():
    print("\n=== RESUMEN POR PRIORIDAD ===")

    conteo = {
        "Low": 0,
        "Medium": 0,
        "High": 0,
        "Critical": 0
    }

    for ticket in tickets:
        prioridad = ticket["prioridad"]

        if prioridad in conteo:
            conteo[prioridad] += 1

    for prioridad in PRIORIDADES_VALIDAS:
        print(f"{prioridad}: {conteo[prioridad]}")

    print(f"Total de tickets: {len(tickets)}")


def ejecutar_menu():
    while True:
        opcion = pedir_opcion()

        if opcion == "1":
            registrar_ticket()

        elif opcion == "2":
            listar_tickets()

        elif opcion == "3":
            buscar_por_solicitante()

        elif opcion == "4":
            mostrar_resumen()

        elif opcion == "5":
            print("\nPrograma finalizado.")
            break

        else:
            print("Error: opción inválida. Seleccione del 1 al 5.")


if __name__ == "__main__":
    ejecutar_menu()