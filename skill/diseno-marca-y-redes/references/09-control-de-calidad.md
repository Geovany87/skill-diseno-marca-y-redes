# Control de calidad y entrega

## Revisiones automáticas (deben dar PASA)
1. `python scripts/contraste.py` sobre cada par de colores que se usa.
2. `python scripts/medidas.py exportes/`: la medida del nombre debe coincidir con la real.
3. Zona segura en las piezas 9:16.
4. Los SVG se abren sin error y el texto está en contornos.
5. Los QR abren su URL. Los videos se revisan con `ffprobe` (duración, 1080x1920, H.264).
6. Ortografía en cada idioma; texto sin cortes ni desbordes.

## Revisión visual (por alguien distinto del autor)
Jerarquía, alineación, espaciado, legibilidad a 16 px, texto sobre fotos (agrega un velo oscuro si hace falta), consistencia con la guía, y el aspecto de "hecho por IA" (degradados morados, brillos, emojis como etiquetas).

## Simulaciones opcionales
Un panel de personas ficticias que leen el copy, y una simulación del presupuesto de anuncios con un escenario conservador y uno medio. Preséntalas siempre como supuestos, nunca como resultados.

## Entrega
1. `python scripts/manifiesto.py crear Entrega/04_Entregables` y copia la huella al certificado.
2. Respaldo en un segundo disco, restauración de prueba y `manifiesto.py verificar`.
3. Paquete de entrega: 01_Contrato · 02_Facturación · 03_PI (cesión o licencia, certificado, manifiesto) · 04_Entregables · 05_Traspaso · 07_Terceros (licencias).
4. Informe: `assets/plantilla-informe-entrega.md`.
