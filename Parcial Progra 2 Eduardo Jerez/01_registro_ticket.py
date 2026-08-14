def normalizar_opcion(valor, opciones):
    valor = valor.strip().lower()

    for opcion in opciones:
        if valor == opcion.lower():
            return opcion

    return None


def main():
    print("=== REGISTRO DE TICKET ===")

    try:
        numero_ticket = int(input("Número de ticket: ").strip())
    except ValueError:
        print("Error: el número de ticket debe ser un número entero.")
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

    # Validar campos vacíos
    if (
        not solicitante
        or not titulo
        or not descripcion
        or not categoria
        or not prioridad
    ):
        print("Error: ningún campo obligatorio puede quedar vacío.")
        return

    categorias_validas = [
        "General",
        "Hardware",
        "Software",
        "Network"
    ]

    prioridades_validas = [
        "Low",
        "Medium",
        "High",
        "Critical"
    ]

    categoria = normalizar_opcion(categoria, categorias_validas)

    if categoria is None:
        print("Error: categoría no válida.")
        return

    prioridad = normalizar_opcion(prioridad, prioridades_validas)

    if prioridad is None:
        print("Error: prioridad no válida.")
        return

    ticket = {
        "numero": numero_ticket,
        "solicitante": solicitante,
        "titulo": titulo,
        "descripcion": descripcion,
        "categoria": categoria,
        "prioridad": prioridad,
        "status": "Open"
    }

    print("\n=== TICKET REGISTRADO ===")
    print(f"Número: {ticket['numero']}")
    print(f"Solicitante: {ticket['solicitante']}")
    print(f"Título: {ticket['titulo']}")
    print(f"Descripción: {ticket['descripcion']}")
    print(f"Categoría: {ticket['categoria']}")
    print(f"Prioridad: {ticket['prioridad']}")
    print(f"Status: {ticket['status']}")


if __name__ == "__main__":
    main()