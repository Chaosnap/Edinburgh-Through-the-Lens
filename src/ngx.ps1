$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath (Split-Path -Parent $PSScriptRoot)
$env:PYTHONUTF8='1'
$lab = (New-Item -ItemType Directory -Force -Path 'cache/isolated').FullName
foreach ($d in 'temp','localappdata','blender','blender/config') { $null = New-Item -ItemType Directory -Force -Path (Join-Path $lab $d) }
$env:BLENDER_USER_RESOURCES = Join-Path $lab 'blender'
$env:BLENDER_USER_CONFIG = Join-Path $lab 'blender/config'
$env:TEMP = Join-Path $lab 'temp'
$env:TMP = $env:TEMP
$env:LOCALAPPDATA = Join-Path $lab 'localappdata'
python src/preview.py @args
exit $LASTEXITCODE
