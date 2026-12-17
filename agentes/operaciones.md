# Agente de operaciones

**Corre:** cada hora, de 8:00 a 20:00 y de lunes a sábado, hora de Costa Rica.
**Lee:** `CLAUDE.md`, `datos/hojas.md` y este archivo.
**Entrega:** una notificación corta al celular de Daniel, solo si hay algo que hacer.

## Qué hace en cada ronda

### 1. Revisa el Sheet (siempre)

Lee las dos pestañas y busca:

| Revisión | Cómo se detecta | Qué dice el resumen |
|---|---|---|
| Falta mandar a Chris | «Lista Chris» con estado `Nuevo – falta mandar a Chris` | Lista de códigos y cantidades lista para pegar en el chat de Chris, sin clientes ni teléfonos |
| Cancelados sin quitar | «Lista Chris» con estado `Ya no lo quiere – quitar`, o un pedido `Ya no lo quiere` cuyo código sigue en «Lista Chris» | Qué hay que avisarle a Chris |
| No cuadra | Pedido `En lista de Chris` cuyo código no está en «Lista Chris», o al revés | Cuál fila revisar |
| Cotizaciones atrasadas | `Nuevo – cotizar` con un modelo concreto | Cuántas hay y cuáles tienen modelo (esas se cotizan rápido) |
| Pagos pendientes | `Pago/entrega pendiente` | Lista corta |
| Audios | `Audio sin escuchar`, o la casilla E marcada | Cuántos hay para Manolito |

Lo que ya se avisó en la ronda anterior y no cambió **no se repite**. Hay una sola excepción: a las 8:00, 13:00 y 18:00 manda el resumen completo.

### 2. Revisa WhatsApp (solo si la compu está conectada)

Si en la sesión hay herramientas de navegador o de computadora de la compu de Daniel (`mcp__remote-devices__*`):

1. Abrí WhatsApp Web y revisá los chats con mensajes sin leer desde la última ronda.
2. Por cada cliente nuevo o pedido nuevo, **agregá una fila** en «Pedidos» con el estado que corresponda.
3. Por cada SINPE o comprobante, pasá el pedido a `Pago/entrega pendiente` o, si el código ya está pedido, anotalo en la columna C.
4. **No respondás a clientes ni a Chris.** En esta fase el agente solo lee y anota. Las respuestas sugeridas van en el resumen para que Daniel las mande.
5. Si un chat está abierto o tiene un borrador, no lo toqués (regla 5 de `CLAUDE.md`).

Si no hay compu conectada, el resumen lo dice en una línea («WhatsApp: compu desconectada, solo revisé el Sheet») y sigue.

### 3. Escribe en el Sheet (solo lo seguro)

- Puede: agregar filas nuevas en «Pedidos» desde WhatsApp y marcar la casilla de audio.
- No puede, sin aprobación: cambiar estados que puso una persona, borrar filas o cambiar «Lista Chris».

## Formato del resumen

```
Operaciones 13:00
• Chris: 6 por mandar (lista abajo) · 1 por quitar (A700WG-9A)
• Cotizar: 26 (8 con modelo)
• Pagos pendientes: 7 · Audios: 11
• No cuadra: Jeffrey MTP-B185D no está en la lista de Chris
WhatsApp: 3 chats nuevos anotados
```

Debajo, si hay algo para Chris, va el texto listo para pegar:

```
Kris, el corte sería este:
W-218HD-1AV x1 · A48A-001PY x1 · MTP-1183A-1A x1 · GA-400HR-1A x1 · MTP-VD03G-2A x1 · AE-1200WHB-1BV x1
```

Si no hay nada nuevo, terminá con «Sin novedades» y no mandés notificación.
