# Guía de instalación paso a paso (Windows 10/11)

Comandos comprobados en las páginas oficiales el 18 de diciembre de 2026. Ejecútalos en **PowerShell**. Las contraseñas, los pagos y las ventanas de "Permitir acceso" los haces tú, nunca Claude.

## Paso 1. Claude
1. Necesitas un plan Pro, Max, Team o Enterprise. El plan gratis no incluye Claude Code.
2. Instala Claude Code:
   ```powershell
   irm https://claude.ai/install.ps1 | iex
   ```
   Otra opción: `winget install Anthropic.ClaudeCode`.
3. Abre una terminal **nueva** y escribe `claude --version`. Si algo falla, `claude doctor` te dice qué.
4. Escribe `claude` y entra con tu cuenta en el navegador.

## Paso 2. Programas base
```powershell
winget install Git.Git
winget install Python.Python.3.13
winget install OpenJS.NodeJS.LTS
winget install Gyan.FFmpeg
winget install Inkscape.Inkscape
```
Con el script incluido: `herramientas\instalar-herramientas.ps1` muestra la lista y `-Aplicar` la instala. Para comprobar qué tienes: `herramientas\verificar-instalacion.ps1`.

## Paso 3. Programas de diseño (elige una combinación de `07-INFORME-DE-AHORRO-Y-ALTERNATIVAS.md`)
- **Principal, Adobe:** instala la app Creative Cloud desde adobe.com y desde ella Photoshop, Illustrator, InDesign y Acrobat (más Premiere y After Effects si haces video). Creative Cloud Pro cuesta US$34.99/mes en plan anual. Decides tú.
- **Segunda opción, Canva:** canva.com (en el navegador).
- **Código abierto:** Inkscape (paso 2), GIMP, Krita, Scribus, Kdenlive, Audacity y OBS, descargados de sus páginas oficiales.
- **Affinity (gratis):** affinity.studio > Download for Windows. Pide entrar con una cuenta Canva gratis.

## Paso 4. Instalar esta skill
**En Claude Code:**
```powershell
Copy-Item -Recurse ".\skill\diseno-marca-y-redes" "$env:USERPROFILE\.claude\skills\"
```
En Claude escribe `/skills` y busca `diseno-marca-y-redes`. Si no aparece, escribe `/reload-skills`.

**En la app de Claude (web o escritorio):**
1. Activa Configuración > Capacidades > "Ejecución de código y creación de archivos".
2. Ve a Plugins > Add > Upload plugin (o Personalizar > Skills > + > Subir una skill) y elige `diseno-marca-y-redes.zip`.

## Paso 5. Plugins de Claude Code (escríbelos dentro de `claude`)
```
/plugin install superpowers@claude-plugins-official
/plugin marketplace add Geovany87/devgio-agentkit
/plugin install devgio-agentkit@devgio
/plugin install frontend-design@claude-plugins-official
/reload-plugins
```
Opcional: `/plugin marketplace add heydamir/unslop`. Antes de instalar cualquier plugin de terceros, revisa qué contiene y desactiva su actualización automática.

## Paso 6. Conectores MCP
1. **Adobe (principal):** en la app de Claude, Configuración > Conectores > Adobe > Conectar. Tú inicias sesión.
2. **Canva (segunda opción):** Configuración > Conectores > Canva. En Claude Code:
   ```powershell
   claude mcp add --transport http Canva https://mcp.canva.com/mcp
   ```
   Este comando salió de un resultado de búsqueda (PISTA). Si falla, usa el conector de la app.
3. **Penpot (código abierto):** en Penpot ve a Your account > Integrations > MCP Server y actívalo. Guarda la clave en tu gestor de contraseñas y no la pegues en el chat. Luego:
   ```powershell
   claude mcp add --transport http penpot https://<tu-dominio-penpot>/mcp/stream
   ```
   Dentro de Claude: `/mcp` > penpot > Authenticate. En el archivo abierto en Penpot: MCP > Connect.
4. **Figma (opcional):** el conector oficial; para editar necesitas un asiento Full.

## Paso 7. Comprobar que todo funciona
```powershell
cd "$env:USERPROFILE\.claude\skills\diseno-marca-y-redes"
python -m unittest discover -s scripts/pruebas
python scripts/contraste.py "#F9FAFB:#111827"
```
Deben salir `OK` y `PASA`. Luego pídele a Claude: "Usa la skill diseno-marca-y-redes y dime en qué fase empezamos".
