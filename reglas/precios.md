# Reglas de precio

Las fórmulas salen de la auditoría del 12/11/2026. `costo` es lo que cobra el distribuidor, en colones y sin IVA.

| Canal | Fórmula |
|---|---|
| Detal | `ceil(costo × 1,13 / 0,77)` |
| Mayoreo | `costo × 1,13 × 1,15` |

- 1,13 es el IVA.
- Detal: el precio deja un 23 % de margen sobre el precio final.
- Mayoreo: 15 % sobre el costo con IVA.

## Pendiente de confirmar con Daniel

- **El redondeo.** Los precios publicados terminan en ,900 (₡12.900, ₡19.900). Hay que confirmar si el detal se redondea hacia arriba al siguiente ₡…900 o solo al colón. Mientras tanto, `scripts/precio.py` redondea hacia arriba al colón y muestra aparte la sugerencia en ₡…900.
- **El mayoreo.** Falta saber si también se redondea.

Implementación: `scripts/precio.py`.
