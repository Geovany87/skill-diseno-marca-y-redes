# Herramientas, plugins, skills y conectores (MCP)

Revisado el 2026-12-18. Etiquetas: V1 = una fuente oficial leída ese día, V2 = dos, V3 = tres. CONOCIDO = dato estable (licencia, función) que no se volvió a leer ese día. SIN VERIFICAR = no se pudo abrir la página oficial. Comprueba los precios antes de recomendarlos a un cliente.
Instalación paso a paso: `01-GUIA-DE-INSTALACION.md`. Comparación de costos: `07-INFORME-DE-AHORRO-Y-ALTERNATIVAS.md`.

## 1. Orden de preferencia

1. **Principal: Adobe.** Formatos estándar de la industria (AI, PSD, INDD, PDF/X), un conector oficial para Claude probado en diciembre de 2026, y PDF accesibles. Se maneja por script: Photoshop e InDesign por COM o ExtendScript.
2. **Segunda opción: Canva.** Rápida para plantillas y redes, buena para clientes que editan solos, y tiene conector para Claude. Tiene menos control de impresión y del archivo maestro.
3. **Ahorro: código abierto.** Inkscape, GIMP, Krita, Scribus, Penpot, Kdenlive, Blender y otros. Todos producen formatos abiertos (SVG, PDF, PNG) que sobreviven a cualquier suscripción.

Regla: guarda siempre el maestro nativo y también una copia SVG o PDF.

## 2. Base (obligatoria)

| Herramienta | Para qué | Instalar (Windows) | Etiqueta |
|---|---|---|---|
| Claude Code | Ejecutar la skill, los scripts y los agentes. Necesita un plan Pro, Max, Team o Enterprise | `irm https://claude.ai/install.ps1 \| iex` o `winget install Anthropic.ClaudeCode` | V1 |
| Python 3.13 o más nuevo | Scripts de la skill | `winget install Python.Python.3.13` | V1 |
| Git for Windows | Carpetas y versiones aparte | `winget install Git.Git` | V1 |
| Node.js LTS (v26) | sharp, Penpot MCP, Remotion | `winget install OpenJS.NodeJS.LTS` | V2 |

## 3. Programas por especialidad (Adobe → Canva → código abierto)

| Especialidad | Principal (Adobe) | Segunda (Canva y otros) | Código abierto recomendado |
|---|---|---|---|
| Logo y vector | Illustrator | Canva (limitado), Affinity (gratis, no es código abierto) | **Inkscape 1.4.4** (GPL, V2), `winget install Inkscape.Inkscape` |
| Foto y retoque | Photoshop, Lightroom | Canva, Affinity | **GIMP** (GPL), **darktable** para fotos RAW (GPL), CONOCIDO |
| Ilustración y pintura | Photoshop, Fresco | Procreate (iPad, pago) | **Krita** (GPL), CONOCIDO |
| Maquetación e impresión | InDesign (PDF/X, IDML) | Canva Print, Affinity | **Scribus** (GPL; PDF/X y CMYK), CONOCIDO |
| Diseño de pantallas y sitios | Adobe XD ya no recibe desarrollo; usar Figma | Figma (asiento Full para editar), Canva | **Penpot** (MPL-2.0; MCP oficial, V1) |
| Piezas rápidas y plantillas | Adobe Express (gratis; Premium US$9.99/mes, V1) | **Canva** (gratis y pago; plan gratis SIN VERIFICAR) | Penpot con plantillas propias |
| Video | Premiere Pro, After Effects | CapCut, DaVinci Resolve (gratis, no es código abierto) | **Kdenlive**, **Shotcut** (GPL), **FFmpeg** (`winget install Gyan.FFmpeg`, V1) |
| Video por código | n/a | n/a | **Remotion** (código disponible: gratis para personas y empresas de hasta 3 personas, V2) |
| Audio y voz | Audition | n/a | **Audacity** (GPL), CONOCIDO |
| Grabar pantalla | n/a | n/a | **OBS Studio** (GPL), CONOCIDO |
| 3D y mockups | Substance 3D (pago) | Placeit y Smartmockups (pago) | **Blender** (GPL), CONOCIDO |
| Exportar y procesar imágenes por comando | Photoshop Actions | n/a | **sharp** (Node ≥ 20.9, V2), **ImageMagick**, **libvips**, **Squoosh** (web) |
| Limpiar SVG | Illustrator (Exportar SVG) | n/a | **SVGO**, o "SVG simple" de Inkscape |
| Paletas y contraste | Adobe Color | Coolors | `scripts/contraste.py` de esta skill |
| Fuentes | Adobe Fonts (dentro del plan) | Fuentes de Canva | **Google Fonts** (licencia SIL OFL; guarda el archivo de licencia) |

Los datos marcados CONOCIDO describen licencias y funciones estables. Antes de instalar, descarga solo de la página oficial de cada proyecto y comprueba la suma de verificación cuando la publiquen.

## 4. Variaciones según el equipo (rendimiento)

| Equipo | Combinación recomendada | Por qué |
|---|---|---|
| PC modesto (8 GB de RAM, sin GPU dedicada) | Inkscape + GIMP + Scribus + Shotcut + FFmpeg + Canva web | Programas livianos; el video se hace en Shotcut con proxies o directo con FFmpeg |
| PC medio (16 GB de RAM; el de DevGio en dic. 2026: i7-10510U, 16 GB) | Adobe Photoshop + InDesign, Inkscape para vector, Kdenlive o Remotion para video | Probado en este equipo: Photoshop, InDesign, Acrobat, Inkscape y FFmpeg dieron PASA |
| PC fuerte (32 GB o más, GPU dedicada) | Adobe CC completo (Premiere, After Effects), Blender, DaVinci Resolve | Render y efectos rápidos |
| Mac con chip M | Adobe CC o Affinity, Pixelmator Pro, Final Cut o DaVinci | Rendimiento nativo |
| Solo navegador o tableta | Adobe Express, Canva, Penpot (web), Photopea (web, no es código abierto) | No se instala nada |

Consejos de rendimiento: trabaja el video con proxies (copias livianas), exporta las imágenes por comando con sharp en lugar de una por una, deja al menos 20 GB libres en el disco del sistema, y cierra la sincronización en la nube mientras renderizas.

## 5. Plugins de Claude Code

`/plugin marketplace add dueño/repo`, después `/plugin install nombre@marketplace` y `/reload-plugins`. Comprueba con `/plugin`. (V1)

| Plugin | Por qué | Instalar | Etiqueta |
|---|---|---|---|
| Superpowers | Proceso: lluvia de ideas, planes, verificar antes de decir "listo" | `/plugin install superpowers@claude-plugins-official` | V2 |
| DevGio AgentKit (MIT) | Agentes: logo con plano 12x12, revisión de licencias, anuncios e impresión, QA | `/plugin marketplace add Geovany87/devgio-agentkit` y después `/plugin install devgio-agentkit@devgio` | V1 |
| frontend-design | Dirección visual para páginas | `/plugin install frontend-design@claude-plugins-official` | SIN VERIFICAR |
| impeccable | Crítica y pulido de interfaces | `npx impeccable install` | SIN VERIFICAR |
| unslop (CC BY 4.0) | Quita el aspecto de IA de las interfaces | `/plugin marketplace add heydamir/unslop` | V1. Pasó una revisión de seguridad en dic. 2026; fija la versión |
| Canva (plugin de skills) | Flyers, posts, redimensionar | marketplace oficial | SIN VERIFICAR |

Antes de instalar un plugin de terceros: revisa qué incluye (hooks, MCP, scripts), fija la versión y apaga la actualización automática.

## 6. Conectores MCP

| Conector | Prioridad | Cómo | Etiqueta |
|---|---|---|---|
| Adobe | Principal | Configuración > Conectores > Adobe. Incluye Express, Photoshop en la nube, Firefly, fuentes y PDF | V1, probado |
| Canva | Segunda | claude.com/connectors/canva. En Claude Code: `claude mcp add --transport http Canva https://mcp.canva.com/mcp` | V1, el comando es PISTA |
| Penpot | Código abierto | Penpot > Your account > Integrations > MCP Server. La clave se muestra una sola vez y nunca va al chat. Luego `claude mcp add --transport http penpot https://<dominio>/mcp/stream`, `/mcp` > Authenticate, y en el archivo abierto: MCP > Connect | V1 |
| Figma | Opcional | Conector oficial; para editar hace falta un asiento Full | V1 |
| Meta Business Suite o Metricool | Publicar y medir | Siempre con la aprobación del dueño | V1 |

Subir material de clientes a la nube de un tercero requiere el "sí" del dueño cada vez.

## 7. Problemas conocidos

- El navegador integrado de Claude no adjunta archivos locales; los medios los sube el dueño.
- En Meta, los campos de hora se cambian con las flechas, no tecleando.
- Penpot: algunos navegadores Chromium bloquean el servidor local; usa Firefox.
- En PowerShell 5.1 falla `--props` con JSON escrito en la línea; usa un archivo.
- Affinity no tiene scripts: sus pruebas son manuales.
- @resvg/resvg-js no publica una versión estable desde marzo de 2024; pruébalo en tu versión de Node antes de depender de él.
