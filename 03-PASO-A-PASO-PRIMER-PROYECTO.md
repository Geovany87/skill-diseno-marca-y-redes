# Paso a paso: tu primer proyecto (un logo y 4 posts)

1. **Crea la carpeta del proyecto:** `Proyectos\Cliente-X\` con las subcarpetas `maestros\`, `exportes\` y `entrega\`.
2. **Abre Claude** dentro de esa carpeta (`claude`) y escribe:
   > Usa la skill diseno-marca-y-redes. Proyecto: logo y 4 posts para [negocio]. Clasifícalo y dime qué datos te faltan.
3. **Llena el brief** que te da Claude (`assets/plantilla-brief.md`) y apruébalo.
4. **Investigación:** pide "investiga 10 competidores y las medidas actuales de Instagram, con fuente y fecha".
5. **Logo:** pide 3 conceptos en negro; elige uno; pide el Plano 12x12 y los exportes.
6. **Derechos:** pide la Revisión de Derechos. Haz tú la búsqueda en USPTO si Claude no puede.
7. **Posts:** pide 4 posts de 1080x1350 con el copy en ES y EN.
8. **Revisión automática:**
   ```powershell
   python "$env:USERPROFILE\.claude\skills\diseno-marca-y-redes\scripts\medidas.py" exportes
   python "$env:USERPROFILE\.claude\skills\diseno-marca-y-redes\scripts\contraste.py" "#FFFFFF:#1E3A8A"
   ```
   Cambia el par de colores por los de tu paleta: `"FONDO:TEXTO"`.
9. **Revisión cruzada:** pide "revisa como alguien que no hizo esto: derechos, accesibilidad y calidad".
10. **Evidencia y respaldo:** `manifiesto.py crear entrega\04_Entregables`, haz una copia en otro disco y luego `verificar`.
11. **Aprobación:** muestra las piezas al cliente. Solo con su "sí" se publica o se imprime.
12. **Bitácora:** pide "escribe la bitácora de la sesión".
