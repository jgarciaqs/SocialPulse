<#
SocialPulse · Tarea 3.4.2 · Distribución del sentimiento
Ejecuta todo el proceso de principio a fin:
  1. Comprueba Python (3.10 o superior)
  2. Crea el entorno aislado .venv (solo la primera vez)
  3. Instala las librerías con las versiones fijadas en requirements.txt
  4. Prueba el modelo con 200 reseñas y pide confirmación
  5. Clasifica el corpus completo (dataset\sentimiento.csv + metadatos)
  6. Genera el gráfico y la tabla en outputs\
Uso:   .\ejecutar_sentimiento.ps1             (con prueba y confirmación)
       .\ejecutar_sentimiento.ps1 -SinPrueba  (directo al corpus completo)
#>
param([switch]$SinPrueba)
$ErrorActionPreference = "Stop"
# Carpeta del proyecto: la que contiene scripts\ y dataset\ (esta misma o la de arriba)
$raiz = if (Test-Path (Join-Path $PSScriptRoot "scripts")) { $PSScriptRoot } else { Split-Path $PSScriptRoot -Parent }
Set-Location -Path $raiz
$requisitos = Join-Path $PSScriptRoot "requirements.txt"
$env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

function Paso($n, $texto) { Write-Host ""; Write-Host "=== Paso $n · $texto ===" -ForegroundColor Cyan }
function Ejecutar { & $args[0] $args[1..($args.Count-1)]; if ($LASTEXITCODE -ne 0) { throw "Falló: $($args -join ' ')" } }

Paso 1 "Comprobar Python"
$py = Get-Command python -ErrorAction SilentlyContinue
if (-not $py) { throw "No se encuentra Python. Instálalo desde https://www.python.org/downloads/ marcando 'Add python.exe to PATH'." }
$ver = (& python -c "import sys; print('%d.%d' % sys.version_info[:2])" 2>$null)
if (-not $ver) { throw "El comando python no responde (puede ser el acceso directo de Microsoft Store). Instala Python desde https://www.python.org/downloads/ marcando 'Add python.exe to PATH'." }
if ([version]$ver -lt [version]"3.10") { throw "Hace falta Python 3.10 o superior (tienes $ver)." }
Write-Host "Python $ver encontrado."

Paso 2 "Entorno aislado .venv"
if (-not (Test-Path ".venv\Scripts\python.exe")) { Ejecutar python -m venv .venv; Write-Host "Entorno creado." }
else { Write-Host "El entorno ya existe, se reutiliza." }
$vpy = Join-Path $raiz ".venv\Scripts\python.exe"

Paso 3 "Instalar librerías (requirements.txt)"
Ejecutar $vpy -m pip install --upgrade pip --quiet
Ejecutar $vpy -m pip install -r $requisitos

foreach ($f in "dataset\datos.csv","scripts\sentimiento.py","scripts\grafico_sentimiento.py") { if (-not (Test-Path $f)) { throw "No se encuentra $f dentro de $raiz" } }
Write-Host "Carpeta del proyecto: $raiz"

if (-not $SinPrueba) {
    Paso 4 "Prueba con 200 reseñas (la 1.ª vez descarga el modelo, ~1 GB)"
    Ejecutar $vpy scripts\sentimiento.py dataset\datos.csv dataset\prueba_200.csv 200
    $r = Read-Host "¿Los resultados tienen sentido? Escribe S para seguir con el corpus completo"
    if ($r -notmatch "^[sS]") { Write-Host "Detenido. Revisa dataset\prueba_200.csv"; exit 0 }
}

Paso 5 "Corpus completo (puede tardar 20-40 min)"
Ejecutar $vpy scripts\sentimiento.py dataset\datos.csv dataset\sentimiento.csv

Paso 6 "Gráfico y tabla"
Ejecutar $vpy scripts\grafico_sentimiento.py dataset\sentimiento.csv outputs

Write-Host ""
Write-Host "Terminado. Resultados:" -ForegroundColor Green
Write-Host "  dataset\sentimiento.csv              (una fila por reseña)"
Write-Host "  dataset\sentimiento_metadatos.json   (modelo, versión, parámetros, huellas)"
Write-Host "  outputs\distribucion_sentimiento.png / .csv / .md"
