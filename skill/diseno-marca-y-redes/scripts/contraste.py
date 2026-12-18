"""Revisa el contraste de color segun WCAG 2.2 (formula de luminancia relativa).

Uso:
    python contraste.py "#F9FAFB:#111827" "#2563EB:#FFFFFF"
    python contraste.py "#FFFFFF:#777777" --minimo 3

Cada par es FONDO:PRIMER_PLANO. El orden no cambia el resultado.
Umbrales WCAG 2.2 AA: texto normal 4.5:1; texto grande (24 px, o 18.66 px en
negrita) y graficos o bordes de controles 3:1. Los logotipos estan exentos del
criterio de texto, pero la marca debe verse: revisa igual sus pares de color.

Codigo de salida: 0 si todos los pares llegan al minimo, 1 si alguno falla,
2 si hay un error de formato.
"""
import argparse
import sys


def _canal(valor_8bits):
    c = valor_8bits / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def hex_a_rgb(texto):
    t = texto.strip().lstrip("#")
    if len(t) == 3:
        t = "".join(ch * 2 for ch in t)
    if len(t) != 6:
        raise ValueError(f"Color no valido: {texto!r} (usa #RRGGBB o #RGB)")
    try:
        return tuple(int(t[i:i + 2], 16) for i in (0, 2, 4))
    except ValueError as exc:
        raise ValueError(f"Color no valido: {texto!r}") from exc


def luminancia(texto_hex):
    r, g, b = (_canal(v) for v in hex_a_rgb(texto_hex))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def razon_contraste(color_a, color_b):
    la, lb = luminancia(color_a), luminancia(color_b)
    claro, oscuro = max(la, lb), min(la, lb)
    return (claro + 0.05) / (oscuro + 0.05)


def _veredicto(razon, minimo):
    return "PASA" if razon + 1e-9 >= minimo else "FALLA"


def main(argv=None):
    p = argparse.ArgumentParser(description="Contraste WCAG 2.2 para pares FONDO:PRIMER_PLANO")
    p.add_argument("pares", nargs="+", help='Pares como "#F9FAFB:#111827"')
    p.add_argument("--minimo", type=float, default=4.5,
                   help="Minimo exigido (4.5 texto normal; 3 texto grande o graficos). Por defecto 4.5")
    args = p.parse_args(argv)

    hubo_falla = False
    print(f"{'Par':<22} {'Razon':>7}  Texto 4.5  Grande/graficos 3  Minimo {args.minimo:g}")
    for par in args.pares:
        if ":" not in par:
            print(f"Error: falta ':' en {par!r}", file=sys.stderr)
            return 2
        fondo, frente = par.split(":", 1)
        try:
            r = razon_contraste(fondo, frente)
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 2
        v = _veredicto(r, args.minimo)
        hubo_falla = hubo_falla or v == "FALLA"
        print(f"{par:<22} {r:>6.2f}:1  {_veredicto(r, 4.5):<9}  {_veredicto(r, 3.0):<17}  {v}")
    return 1 if hubo_falla else 0


if __name__ == "__main__":
    sys.exit(main())
