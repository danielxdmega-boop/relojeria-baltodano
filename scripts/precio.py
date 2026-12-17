"""Precios de Relojería Baltodano.

Uso:
    python3 scripts/precio.py 10000          # detal y mayoreo para un costo
    python3 scripts/precio.py 10000 15500    # varios costos

Ver reglas/precios.md. El redondeo final está pendiente de confirmar.
"""
import math
import sys

IVA = 1.13
MARGEN_DETAL = 0.77      # el precio deja un 23 % de margen
MARGEN_MAYOREO = 1.15    # 15 % sobre el costo con IVA


def precio_detal(costo: float) -> int:
    """Precio de detal, redondeado hacia arriba al colón."""
    return math.ceil(round(costo * IVA / MARGEN_DETAL, 6))


def precio_mayoreo(costo: float) -> int:
    """Precio de mayoreo, redondeado hacia arriba al colón (redondeo por confirmar)."""
    return math.ceil(round(costo * IVA * MARGEN_MAYOREO, 6))


def a_novecientos(precio: int) -> int:
    """Sugerencia: el siguiente precio que termina en ,900 (p. ej. 12.345 -> 12.900)."""
    base = (precio // 1000) * 1000 + 900
    return base if base >= precio else base + 1000


def colones(n: int) -> str:
    return "₡" + f"{n:,}".replace(",", ".")


def main(args: list[str]) -> None:
    if not args:
        print(__doc__)
        return
    for a in args:
        costo = float(a.replace(".", "").replace(",", "."))
        d = precio_detal(costo)
        m = precio_mayoreo(costo)
        print(f"costo {colones(int(costo))}: detal {colones(d)} "
              f"(sugerido {colones(a_novecientos(d))}), mayoreo {colones(m)}")


if __name__ == "__main__":
    main(sys.argv[1:])
