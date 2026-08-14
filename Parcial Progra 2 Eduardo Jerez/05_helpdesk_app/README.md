# Miniaplicación HelpDesk EDU

Miniaplicación desarrollada en Python utilizando programación
orientada a objetos y organización modular.

## Estructura

- `modelos.py`: contiene las clases Usuario y Ticket.
- `servicios.py`: contiene la lógica para registrar, listar, buscar,
  asignar técnicos y cambiar estados.
- `main.py`: contiene el menú y el punto de entrada del programa.

## Ejecución

Abrir una terminal dentro de la carpeta `05_helpdesk_app` y ejecutar:

python main.py

## Flujo probado

1. Crear un solicitante.
2. Crear un técnico.
3. Registrar un ticket.
4. Listar los tickets.
5. Buscar el ticket por ID.
6. Asignar el técnico al ticket.
7. Cambiar el estado del ticket a `In Progress`.
8. Listar nuevamente el ticket para comprobar los cambios.

El programa utiliza almacenamiento en memoria mediante una lista
de objetos Ticket.