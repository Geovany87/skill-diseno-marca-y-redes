"""Manifiesto SHA-256 de una carpeta de entrega (prueba de que los archivos no cambiaron).

Uso:
    python manifiesto.py crear "Cliente - Proyecto - Entrega/04_Entregables"
        Escribe manifiesto-sha256.csv (ruta, bytes, sha256) dentro de la carpeta
        e imprime la huella del manifiesto para copiarla en el certificado.
    python manifiesto.py verificar "Cliente - Proyecto - Entrega/04_Entregables"
        Vuelve a calcular todo y reporta CAMBIADO, FALTA o NUEVO.

Un hash prueba que los archivos no cambiaron desde esa fecha. No es un
registro de derechos de autor ni de marca.
Codigo de salida: 0 sin problemas; 1 con diferencias; 2 error de uso.
"""
import argparse
import csv
import hashlib
import io
import os
import sys

NOMBRE_CSV = "manifiesto-sha256.csv"
IGNORAR = {NOMBRE_CSV, "Thumbs.db", ".DS_Store", "desktop.ini"}


def _sha256(ruta):
    h = hashlib.sha256()
    with open(ruta, "rb") as f:
        for trozo in iter(lambda: f.read(1024 * 1024), b""):
            h.update(trozo)
    return h.hexdigest()


def _inventario(carpeta):
    filas = []
    for raiz, dirs, nombres in os.walk(carpeta):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".git"))
        for n in sorted(nombres):
            if n in IGNORAR:
                continue
            ruta = os.path.join(raiz, n)
            rel = os.path.relpath(ruta, carpeta).replace(os.sep, "/")
            filas.append({"ruta": rel, "bytes": str(os.path.getsize(ruta)), "sha256": _sha256(ruta)})
    return sorted(filas, key=lambda r: r["ruta"])


def _csv_texto(filas):
    salida = io.StringIO()
    w = csv.DictWriter(salida, fieldnames=["ruta", "bytes", "sha256"], lineterminator="\n")
    w.writeheader()
    w.writerows(filas)
    return salida.getvalue()


def crear(carpeta):
    """Escribe el manifiesto y devuelve la huella SHA-256 del propio manifiesto."""
    texto = _csv_texto(_inventario(carpeta))
    with open(os.path.join(carpeta, NOMBRE_CSV), "w", encoding="utf-8", newline="") as f:
        f.write(texto)
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()


def verificar(carpeta):
    ruta_csv = os.path.join(carpeta, NOMBRE_CSV)
    with open(ruta_csv, newline="", encoding="utf-8") as f:
        antes = {r["ruta"]: r for r in csv.DictReader(f)}
    ahora = {r["ruta"]: r for r in _inventario(carpeta)}
    problemas = []
    for ruta, fila in sorted(antes.items()):
        if ruta not in ahora:
            problemas.append(f"FALTA     {ruta}")
        elif ahora[ruta]["sha256"] != fila["sha256"]:
            problemas.append(f"CAMBIADO  {ruta}")
    for ruta in sorted(set(ahora) - set(antes)):
        problemas.append(f"NUEVO     {ruta}")
    return problemas


def main(argv=None):
    p = argparse.ArgumentParser(description="Manifiesto SHA-256 de entregables")
    p.add_argument("accion", choices=["crear", "verificar"])
    p.add_argument("carpeta")
    args = p.parse_args(argv)
    if not os.path.isdir(args.carpeta):
        print(f"Error: no existe la carpeta {args.carpeta!r}", file=sys.stderr)
        return 2
    if args.accion == "crear":
        huella = crear(args.carpeta)
        total = sum(1 for _ in open(os.path.join(args.carpeta, NOMBRE_CSV), encoding="utf-8")) - 1
        print(f"Manifiesto escrito: {os.path.join(args.carpeta, NOMBRE_CSV)} ({total} archivos)")
        print(f"Huella SHA-256 del manifiesto: {huella}")
        return 0
    try:
        problemas = verificar(args.carpeta)
    except FileNotFoundError:
        print(f"Error: no hay {NOMBRE_CSV} en la carpeta; usa 'crear' primero", file=sys.stderr)
        return 2
    if problemas:
        print("\n".join(problemas))
        print(f"RESULTADO: FALLA ({len(problemas)} diferencias)")
        return 1
    print("RESULTADO: PASA (todos los archivos coinciden con el manifiesto)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
