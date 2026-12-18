# Identidad: color, tipografía y guía de marca

## Color
- La paleta es del cliente. No la inventes ni la cambies; si falta un color, pregunta.
- Usa un color de acento principal y neutros. Define cada color en HEX, RGB, CMYK y OKLCH, y anota su equivalente Pantone si se va a imprimir. Confirma siempre el color con una prueba física.
- Contraste WCAG 2.2 AA: texto 4.5:1; texto grande (24 px, o 18.66 px en negrita) y gráficos 3:1. Revisa cada par que de verdad se usa: `python scripts/contraste.py "FONDO:TEXTO"`.
- Ejemplo real: un marco azul #285CA3 sobre #0B182A dio 2.67:1 (FALLA para gráficos). Como era decorativo, la decisión quedó en manos del responsable de marca.

## Tipografía
- Como máximo dos familias. Preferencia: Google Fonts con licencia SIL OFL (se pueden usar en logos; no se puede vender la fuente). Guarda el archivo de licencia junto a los maestros.
- Escala de tamaños: 12, 14, 16, 18, 20, 24, 30, 36, 48, 60. El texto de lectura entre 16 y 18 px, con interlineado de 1.5 a 1.7 y de 50 a 75 caracteres por línea.
- Espaciado en una cuadrícula de 8 px: 4, 8, 12, 16, 24, 32, 48, 64 y 96.

## Guía de marca (mínimo 6 páginas)
Portada · logo y sus bloqueos · espacio libre y tamaños · color con sus contrastes · tipografía · usos correctos e incorrectos. Expórtala en PDF con etiquetas de accesibilidad (texto alternativo en las figuras, orden de lectura e idioma).
