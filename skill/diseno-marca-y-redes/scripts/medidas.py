"""Comprueba que las piezas exportadas tengan las medidas correctas.

Lee PNG, JPEG, WebP, GIF y SVG sin librerias externas.

Uso:
    python medidas.py carpeta_de_exportes
        Revisa cada archivo cuyo nombre lleva la medida, por ejemplo
        post_1080x1350.png o reel_1080x1920.jpg.
    python medidas.py historia.png --formato historia
    python medidas.py portada.png --esperado 1640x624
    python medidas.py --zona-segura 1080x1920
        Muestra los margenes de la zona segura para video vertical 9:16.
    python medidas.py --lista
        Muestra los formatos predefinidos.

Codigo de salida: 0 todo PASA; 1 alguna medida FALLA; 2 error de uso.
Los formatos predefinidos vienen de la investigacion de diciembre de 2026.
Las plataformas cambian: confirma en la pagina oficial si la nota tiene mas
de 30 dias (ver references/04-redes-sociales.md).
"""
import argparse
import os
import re
import struct
import sys

FORMATOS = {
    "feed-4x5": (1080, 1350),
    "cuadrado": (1080, 1080),
    "historia": (1080, 1920),
    "reel": (1080, 1920),
    "vista-enlace": (1200, 630),
    "fb-perfil": (720, 720),
    "fb-portada": (1640, 624),
    "hero-web": (1920, 1080),
    "encabezado-email": (1200, 400),
    "favicon-16": (16, 16),
    "favicon-32": (32, 32),
    "icono-apple-180": (180, 180),
    "icono-192": (192, 192),
    "icono-512": (512, 512),
}

EXTENSIONES = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}
PATRON_MEDIDA = re.compile(r"(?<!\d)(\d{2,5})x(\d{2,5})(?!\d)", re.IGNORECASE)


def _png(f):
    cab = f.read(24)
    if cab[:8] != b"\x89PNG\r\n\x1a\n" or cab[12:16] != b"IHDR":
        raise ValueError("PNG no valido")
    return struct.unpack(">II", cab[16:24])


def _gif(f):
    cab = f.read(10)
    if cab[:6] not in (b"GIF87a", b"GIF89a"):
        raise ValueError("GIF no valido")
    return struct.unpack("<HH", cab[6:10])


def _jpeg(f):
    if f.read(2) != b"\xff\xd8":
        raise ValueError("JPEG no valido")
    sof = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
    while True:
        b = f.read(1)
        while b and b != b"\xff":
            b = f.read(1)
        while b == b"\xff":
            b = f.read(1)
        if not b:
            raise ValueError("JPEG sin bloque de medidas (SOF)")
        marcador = b[0]
        if marcador in (0xD8, 0xD9) or 0xD0 <= marcador <= 0xD7:
            continue
        largo = struct.unpack(">H", f.read(2))[0]
        if marcador in sof:
            _precision, alto, ancho = struct.unpack(">BHH", f.read(5))
            return ancho, alto
        f.seek(largo - 2, os.SEEK_CUR)


def _webp(f):
    cab = f.read(30)
    if cab[:4] != b"RIFF" or cab[8:12] != b"WEBP":
        raise ValueError("WebP no valido")
    tipo = cab[12:16]
    if tipo == b"VP8X":
        ancho = int.from_bytes(cab[24:27], "little") + 1
        alto = int.from_bytes(cab[27:30], "little") + 1
        return ancho, alto
    if tipo == b"VP8 ":
        ancho, alto = struct.unpack("<HH", cab[26:30])
        return ancho & 0x3FFF, alto & 0x3FFF
    if tipo == b"VP8L":
        bits = int.from_bytes(cab[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    raise ValueError("WebP con formato desconocido")


def _numero_svg(valor):
    m = re.match(r"\s*([0-9.]+)\s*(px)?\s*$", valor or "")
    return round(float(m.group(1))) if m else None


def _svg(ruta):
    with open(ruta, encoding="utf-8", errors="replace") as f:
        texto = f.read(20000)
    etiqueta = re.search(r"<svg\b[^>]*>", texto, re.IGNORECASE | re.DOTALL)
    if not etiqueta:
        raise ValueError("SVG sin etiqueta <svg>")
    attrs = dict(re.findall(r'([\w:-]+)\s*=\s*["\']([^"\']*)["\']', etiqueta.group(0)))
    ancho, alto = _numero_svg(attrs.get("width")), _numero_svg(attrs.get("height"))
    if ancho and alto:
        return ancho, alto
    caja = attrs.get("viewBox") or attrs.get("viewbox")
    if caja:
        partes = re.split(r"[\s,]+", caja.strip())
        if len(partes) == 4:
            return round(float(partes[2])), round(float(partes[3]))
    raise ValueError("SVG sin width/height ni viewBox")


def leer_medidas(ruta):
    ext = os.path.splitext(ruta)[1].lower()
    if ext == ".svg":
        return _svg(ruta)
    with open(ruta, "rb") as f:
        lector = {".png": _png, ".gif": _gif, ".jpg": _jpeg, ".jpeg": _jpeg, ".webp": _webp}.get(ext)
        if not lector:
            raise ValueError(f"Extension no soportada: {ext}")
        return tuple(lector(f))


def medida_en_nombre(nombre):
    m = PATRON_MEDIDA.search(os.path.basename(nombre))
    return (int(m.group(1)), int(m.group(2))) if m else None


def zona_segura_vertical(ancho, alto):
    """Margenes para video vertical 9:16 (guia de anuncios de Meta, dic. 2026):
    14 % arriba, 35 % abajo y 6 % a cada lado sin texto, logo ni sujeto clave."""
    return {
        "arriba": round(alto * 0.14),
        "abajo": round(alto * 0.35),
        "lados": round(ancho * 0.06),
    }


def _archivos(rutas):
    for r in rutas:
        if os.path.isdir(r):
            for raiz, _dirs, nombres in os.walk(r):
                for n in sorted(nombres):
                    if os.path.splitext(n)[1].lower() in EXTENSIONES:
                        yield os.path.join(raiz, n)
        else:
            yield r


def _parse_medida(texto):
    m = re.fullmatch(r"\s*(\d+)\s*[xX]\s*(\d+)\s*", texto or "")
    if not m:
        raise ValueError(f"Medida no valida: {texto!r} (usa ANCHOxALTO, ej. 1080x1350)")
    return int(m.group(1)), int(m.group(2))


def main(argv=None):
    p = argparse.ArgumentParser(description="Comprueba medidas de imagenes exportadas")
    p.add_argument("rutas", nargs="*", help="Archivos o carpetas")
    grupo = p.add_mutually_exclusive_group()
    grupo.add_argument("--formato", choices=sorted(FORMATOS), help="Formato predefinido esperado")
    grupo.add_argument("--esperado", help="Medida esperada ANCHOxALTO")
    p.add_argument("--zona-segura", metavar="ANCHOxALTO", help="Muestra la zona segura 9:16")
    p.add_argument("--lista", action="store_true", help="Lista los formatos predefinidos")
    args = p.parse_args(argv)

    if args.lista:
        for nombre, (a, h) in sorted(FORMATOS.items()):
            print(f"{nombre:<18} {a}x{h}")
        return 0
    if args.zona_segura:
        try:
            a, h = _parse_medida(args.zona_segura)
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 2
        z = zona_segura_vertical(a, h)
        print(f"Zona segura para {a}x{h}: deja libres {z['arriba']} px arriba, "
              f"{z['abajo']} px abajo y {z['lados']} px a cada lado.")
        print(f"Area util: x {z['lados']}..{a - z['lados']}, y {z['arriba']}..{h - z['abajo']}")
        return 0
    if not args.rutas:
        p.print_usage(sys.stderr)
        return 2

    fijo = None
    try:
        if args.formato:
            fijo = FORMATOS[args.formato]
        elif args.esperado:
            fijo = _parse_medida(args.esperado)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    hubo_falla = False
    revisados = 0
    for ruta in _archivos(args.rutas):
        esperado = fijo or medida_en_nombre(ruta)
        try:
            real = leer_medidas(ruta)
        except (OSError, ValueError, struct.error) as exc:
            print(f"FALLA    {ruta}: no se pudo leer ({exc})")
            hubo_falla = True
            continue
        revisados += 1
        if esperado is None:
            print(f"SIN META {ruta}: {real[0]}x{real[1]} (el nombre no dice la medida; usa --formato o --esperado)")
            continue
        ok = tuple(real) == tuple(esperado)
        hubo_falla = hubo_falla or not ok
        print(f"{'PASA ' if ok else 'FALLA'}    {ruta}: real {real[0]}x{real[1]}, esperado {esperado[0]}x{esperado[1]}")
    if revisados == 0 and not hubo_falla:
        print("No se encontraron imagenes para revisar.")
    return 1 if hubo_falla else 0


if __name__ == "__main__":
    sys.exit(main())
