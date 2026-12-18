# Instala las herramientas base con winget. Por defecto SOLO muestra lo que haria.
# Uso: .\instalar-herramientas.ps1            (vista previa)
#      .\instalar-herramientas.ps1 -Aplicar   (instala)
param([switch]$Aplicar)
$paquetes = @('Git.Git','Python.Python.3.13','OpenJS.NodeJS.LTS','Gyan.FFmpeg','Inkscape.Inkscape')
foreach ($p in $paquetes) {
  if ($Aplicar) { winget install --id $p -e --source winget }
  else { Write-Output "Se instalaria: $p" }
}
if (-not $Aplicar) { Write-Output 'Vista previa. Agrega -Aplicar para instalar.' }
