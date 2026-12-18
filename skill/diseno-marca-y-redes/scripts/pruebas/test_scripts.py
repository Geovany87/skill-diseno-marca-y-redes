"""Pruebas de los scripts de la skill (solo biblioteca estandar de Python).

Ejecutar desde la carpeta scripts:
    python -m unittest discover -s pruebas -v
"""
import csv
import os
import struct
import subprocess
import sys
import tempfile
import unittest
import zlib

AQUI = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.dirname(AQUI)
sys.path.insert(0, SCRIPTS)

import contraste  # noqa: E402
import manifiesto  # noqa: E402
import medidas  # noqa: E402


def png_bytes(ancho, alto):
    """PNG minimo valido (1 bit de color no importa para leer medidas)."""
    firma = b"\x89PNG\r\n\x1a\n"
    ihdr = struct.pack(">IIBBBBB", ancho, alto, 8, 2, 0, 0, 0)
    bloque_ihdr = struct.pack(">I", len(ihdr)) + b"IHDR" + ihdr
    bloque_ihdr += struct.pack(">I", zlib.crc32(b"IHDR" + ihdr) & 0xFFFFFFFF)
    datos = zlib.compress(b"\x00" * (ancho * 3 + 1) * alto)
    bloque_idat = struct.pack(">I", len(datos)) + b"IDAT" + datos
    bloque_idat += struct.pack(">I", zlib.crc32(b"IDAT" + datos) & 0xFFFFFFFF)
    fin = struct.pack(">I", 0) + b"IEND" + struct.pack(">I", zlib.crc32(b"IEND") & 0xFFFFFFFF)
    return firma + bloque_ihdr + bloque_idat + fin


def jpeg_bytes(ancho, alto):
    """JPEG minimo: SOI, un segmento APP0, SOF0 con medidas, EOI."""
    app0 = b"JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00"
    seg_app0 = b"\xff\xe0" + struct.pack(">H", len(app0) + 2) + app0
    sof = struct.pack(">BHHB", 8, alto, ancho, 1) + b"\x01\x11\x00"
    seg_sof = b"\xff\xc0" + struct.pack(">H", len(sof) + 2) + sof
    return b"\xff\xd8" + seg_app0 + seg_sof + b"\xff\xd9"


def webp_vp8x_bytes(ancho, alto):
    carga = b"\x00\x00\x00\x00" + (ancho - 1).to_bytes(3, "little") + (alto - 1).to_bytes(3, "little")
    trozo = b"VP8X" + struct.pack("<I", len(carga)) + carga
    return b"RIFF" + struct.pack("<I", 4 + len(trozo)) + b"WEBP" + trozo


class PruebasContraste(unittest.TestCase):
    def test_negro_sobre_blanco_es_21(self):
        self.assertAlmostEqual(contraste.razon_contraste("#000000", "#FFFFFF"), 21.0, places=2)

    def test_mismo_color_es_1(self):
        self.assertAlmostEqual(contraste.razon_contraste("#2563EB", "#2563EB"), 1.0, places=2)

    def test_orden_no_importa_y_hex_corto(self):
        a = contraste.razon_contraste("#FFF", "#777777")
        b = contraste.razon_contraste("#777777", "#ffffff")
        self.assertAlmostEqual(a, b, places=4)
        self.assertAlmostEqual(a, 4.48, places=2)  # gris #777 sobre blanco: falla 4.5

    def test_hex_invalido(self):
        with self.assertRaises(ValueError):
            contraste.razon_contraste("#12345", "#FFFFFF")

    def test_cli_falla_si_no_llega_al_minimo(self):
        r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "contraste.py"), "#FFFFFF:#777777"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("FALLA", r.stdout)

    def test_cli_pasa_con_buen_par(self):
        r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "contraste.py"), "#F9FAFB:#111827"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("PASA", r.stdout)


class PruebasMedidas(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def _escribir(self, nombre, datos, modo="wb"):
        ruta = os.path.join(self.dir, nombre)
        with open(ruta, modo) as f:
            f.write(datos)
        return ruta

    def test_png(self):
        ruta = self._escribir("post_1080x1350.png", png_bytes(1080, 1350))
        self.assertEqual(medidas.leer_medidas(ruta), (1080, 1350))

    def test_jpeg(self):
        ruta = self._escribir("foto.jpg", jpeg_bytes(1200, 630))
        self.assertEqual(medidas.leer_medidas(ruta), (1200, 630))

    def test_webp_vp8x(self):
        ruta = self._escribir("foto.webp", webp_vp8x_bytes(1080, 1920))
        self.assertEqual(medidas.leer_medidas(ruta), (1080, 1920))

    def test_svg_con_width_height(self):
        ruta = self._escribir("logo.svg", '<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512"/>', "w")
        self.assertEqual(medidas.leer_medidas(ruta), (512, 512))

    def test_svg_solo_viewbox(self):
        ruta = self._escribir("marca.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 60"></svg>', "w")
        self.assertEqual(medidas.leer_medidas(ruta), (120, 60))

    def test_medida_esperada_desde_nombre(self):
        self.assertEqual(medidas.medida_en_nombre("reel_historia_1080x1920_v2.png"), (1080, 1920))
        self.assertIsNone(medidas.medida_en_nombre("logo-final.png"))

    def test_zona_segura_9x16(self):
        z = medidas.zona_segura_vertical(1080, 1920)
        self.assertEqual(z["arriba"], 269)
        self.assertEqual(z["abajo"], 672)
        self.assertEqual(z["lados"], 65)

    def test_cli_detecta_medida_incorrecta(self):
        self._escribir("post_1080x1350.png", png_bytes(1080, 1080))
        r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "medidas.py"), self.dir],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("FALLA", r.stdout)

    def test_cli_con_formato_predefinido(self):
        ruta = self._escribir("historia.png", png_bytes(1080, 1920))
        r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "medidas.py"), ruta, "--formato", "historia"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("PASA", r.stdout)


class PruebasManifiesto(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = self.tmp.name
        os.makedirs(os.path.join(self.dir, "logos"))
        with open(os.path.join(self.dir, "logos", "marca.svg"), "w", encoding="utf-8") as f:
            f.write("<svg/>")
        with open(os.path.join(self.dir, "guia.pdf"), "wb") as f:
            f.write(b"%PDF-1.7 prueba")

    def tearDown(self):
        self.tmp.cleanup()

    def test_crear_y_verificar_sin_cambios(self):
        huella = manifiesto.crear(self.dir)
        self.assertEqual(len(huella), 64)
        ruta_csv = os.path.join(self.dir, manifiesto.NOMBRE_CSV)
        with open(ruta_csv, newline="", encoding="utf-8") as f:
            filas = list(csv.DictReader(f))
        self.assertEqual(sorted(r["ruta"] for r in filas), ["guia.pdf", "logos/marca.svg"])
        self.assertEqual(manifiesto.verificar(self.dir), [])

    def test_verificar_detecta_cambio(self):
        manifiesto.crear(self.dir)
        with open(os.path.join(self.dir, "guia.pdf"), "ab") as f:
            f.write(b" cambiado")
        problemas = manifiesto.verificar(self.dir)
        self.assertTrue(any("guia.pdf" in p for p in problemas), problemas)

    def test_verificar_detecta_archivo_faltante_y_nuevo(self):
        manifiesto.crear(self.dir)
        os.remove(os.path.join(self.dir, "logos", "marca.svg"))
        with open(os.path.join(self.dir, "extra.png"), "wb") as f:
            f.write(b"x")
        problemas = " | ".join(manifiesto.verificar(self.dir))
        self.assertIn("FALTA", problemas)
        self.assertIn("NUEVO", problemas)


if __name__ == "__main__":
    unittest.main()
