# Reglas de precio

Las fórmulas salen de la auditoría del 12/11/2026. `costo` es lo que cobra el distribuidor, en colones y sin IVA.

| Canal | Fórmula |
|---|---|
| Detal | `ceil(costo × 1,13 / 0,77)` |
| Mayoreo | `costo × 1,13 × 1,15` |

- 1,13 es el IVA.
- Detal: el precio deja un 23 % de margen sobre el precio final.
- Mayoreo: 15 % sobre el costo con IVA.

## Redondeo

- **Detal: hacia arriba al colón exacto** (confirmado por Daniel el 17/12/2026). Ejemplo: costo ₡10.000 → ₡14.676. No se sube a ₡…900.
- **Mayoreo: hacia arriba al colón exacto** (confirmado por Daniel el 17/12/2026). Ejemplo: costo ₡10.000 → ₡12.995.

Implementación: `scripts/precio.py`.
