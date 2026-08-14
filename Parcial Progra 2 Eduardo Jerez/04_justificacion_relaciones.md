# Justificación de relaciones UML - HelpDesk EDU

## User y Ticket como solicitante

La relación entre User y Ticket es una asociación.

Cada Ticket debe tener exactamente un solicitante, por lo que la multiplicidad del lado de User es 1.

Un User puede solicitar cero o muchos Tickets, por lo que la multiplicidad correspondiente es 0..*.

## User y Ticket como técnico

También existe una asociación entre User y Ticket para representar al técnico asignado.

Un Ticket puede no tener técnico o puede tener un único técnico, por lo que la multiplicidad es 0..1.

Un técnico puede atender cero o muchos Tickets.

## Ticket y Comment

La relación entre Ticket y Comment es una composición.

Un Ticket puede contener cero o muchos comentarios.

Cada Comment pertenece a un único Ticket y su existencia depende del Ticket dentro del modelo.

Por esta razón, el rombo negro se coloca del lado de Ticket.

## Ticket y History

La relación entre Ticket y History también es una composición.

Un Ticket puede tener cero o muchos registros de historial.

Cada registro de History pertenece a un único Ticket y representa eventos ocurridos durante su ciclo de vida.

El rombo negro se coloca del lado de Ticket.

## User y Article

La relación entre User y Article se representa como una asociación.

Un User puede crear cero o muchos artículos y cada Article tiene un autor.

## Criterio de ciclo de vida

Comment y History se modelan mediante composición porque dependen directamente del Ticket.

Si el Ticket deja de existir dentro del dominio, sus comentarios y registros de historial dejan de tener sentido de forma independiente.