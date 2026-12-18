# Redes sociales: formatos, contenido y calendario

Revisado entre el 9 y el 10 de diciembre de 2026. Las plataformas cambian a menudo: confirma en la página oficial si pasaron más de 30 días.

## Medidas (Meta: guía de anuncios, V3)
| Ubicación | Proporción | Medida |
|---|---|---|
| Feed de Facebook e Instagram | 4:5 (recomendada) o 1:1 | 1080x1350 o 1080x1080 |
| Historias y Reels | 9:16 | 1080x1920 |
| Foto de perfil de una página de Facebook | 1:1 | 320x320 visible; exportar a 720x720 |
| Portada de una página de Facebook | aprox. 2.7:1 | 851x315 visible; exportar a 1640x624 |
| Vista previa de enlace (Open Graph) | 1.91:1 | 1200x630 |

**Zona segura 9:16:** deja sin texto, logo ni sujetos importantes el 14 % de arriba, el 35 % de abajo y el 6 % de cada lado. En 1080x1920 son 269 px arriba y 672 px abajo. Calcúlala con `python scripts/medidas.py --zona-segura 1080x1920`.

## Qué funciona (datos reales de una página, 90 días, 2026)
- Los reels dieron alrededor del 80 % de las vistas; una publicación con solo un enlace llegó a 0 personas.
- Cuando se deja de publicar, las vistas se detienen. Hay que publicar con constancia.
- Pocas interacciones: agrega una pregunta o una llamada a la acción.
- Mejores horas en ese caso (hora del Este): lunes a miércoles a las 10 am y a las 12 pm; el fin de semana es lo más débil. Mide las tuyas.

## Contenido
- Una idea por pieza, gancho en 1 a 2 segundos, una sola llamada a la acción.
- Bilingüe: el idioma principal del público va primero (por ejemplo `EN / ES` o `ES / EN`), en piezas separadas o en el mismo texto, con menos de unos 90 palabras por idioma. Un hablante nativo revisa cada idioma.
- Muestra trabajos de clientes solo con su permiso escrito.
- Precios: "desde $X", aclarando qué no está incluido.

## Calendario (`assets/plantilla-calendario-contenido.md`)
Fecha y hora con zona horaria · plataforma · formato · copy en cada idioma · archivo · estado (borrador, aprobado, programado, publicado). Nada se programa ni se impulsa sin el "sí" del dueño. Los impulsos (boost) se rechazan por defecto.
