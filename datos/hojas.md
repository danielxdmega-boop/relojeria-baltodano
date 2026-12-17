# Base de datos: el Sheet

**CRM actual (desde 17/12/2026):** «CRM Relojería Baltodano», https://claude.ai/artifact/U1shpMXm2aXFPmFaeeXxMy
Pestañas: «Clientes y pedidos» (una fila por cliente; Estado, Kris, Entrega, Próxima acción, Responsable, Historial), «Bitácora» (una fila por cada cosa que pasa), «Corte Kris», «Inventario».
Se lee igual que abajo, con el conector Claude Docs. Solo funciona en chats y sesiones que tienen ese conector, no en las tareas programadas.

**Sheet anterior (archivo, hasta ~24/11):** «Pedidos y audios desde el viernes»
**Link:** https://claude.ai/artifact/NbufuDTd9jMFCvffx59XLR
**Cómo se lee:** con el conector Claude Docs. Primero `guide(["topic.sheets"])`, después `read` con el link para sacar el nodo `workbook`, y por último `readSheets` / `readCells`. Ningún archivo de este repo tiene una copia de los datos.

## Pestaña «Pedidos» (A:E, encabezado en la fila 1)

| Col | Campo | Valores |
|---|---|---|
| A | Teléfono | `8611-8320` |
| B | Cliente | nombre o vacío |
| C | Qué pidió | código(s) y notas |
| D | Estado | `Nuevo – cotizar` · `En lista de Chris` · `Pago/entrega pendiente` · `Ya no lo quiere` · `Audio sin escuchar` |
| E | Audio (nota Manolito) | casilla |

## Pestaña «Lista Chris» (A:D)

| Col | Campo | Valores |
|---|---|---|
| A | Código | `MTP-1183A-1A` |
| B | Cant. | número |
| C | Cliente(s) | nombre + teléfono (no se le manda a Chris) |
| D | Estado | `Nuevo – falta mandar a Chris` · `Enviado HH:MM` · `Ya no lo quiere – quitar` |

## Reglas para escribir

- Antes de escribir, leé la revisión actual. Si cambió, leé de nuevo.
- No borrés filas. Cambiá el estado.
- No sobrescribás algo que escribió una persona sin avisar en el resumen.
- Cuando un pedido cambia de estado en una pestaña, revisá que la otra cuadre (ver `agentes/operaciones.md`).
