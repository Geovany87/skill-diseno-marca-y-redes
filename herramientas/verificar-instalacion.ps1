# Muestra que programas estan disponibles (solo lectura).
$cmds = @('claude','git','python','node','ffmpeg','inkscape')
foreach ($c in $cmds) {
  $r = Get-Command $c -ErrorAction SilentlyContinue
  if ($r) { Write-Output ("PASA      {0}  {1}" -f $c, $r.Source) } else { Write-Output ("FALTA     {0}" -f $c) }
}
