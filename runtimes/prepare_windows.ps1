param([Parameter(Mandatory=$true)][string]$Audio)
$ErrorActionPreference = 'Stop'
function Check { if ($LASTEXITCODE -ne 0) { throw "Native command failed: $LASTEXITCODE" } }
$source = (Resolve-Path -LiteralPath $Audio).Path
$root = Join-Path $env:LOCALAPPDATA 'HAMAi-runtime'
New-Item -ItemType Directory -Force $root | Out-Null
$venv = Join-Path $root 'venv'
py -3.11 -m venv $venv
Check
$python = Join-Path $venv 'Scripts\python.exe'
& $python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.5.1 torchaudio==2.5.1
Check
& $python -m pip install demucs==4.0.1 soundfile==0.13.1
Check
$models = Join-Path $root 'models'
New-Item -ItemType Directory -Force $models | Out-Null
$weight = Join-Path $models '955717e8-8726e21a.th'
$expected = '8726e21a993978c7ba086d3872e7608d7d5bfca646ca4aca459ffda844faa8b4'
if (!(Test-Path $weight)) {
  Invoke-WebRequest -Uri 'https://dl.fbaipublicfiles.com/demucs/hybrid_transformer/955717e8-8726e21a.th' -OutFile "$weight.tmp"
  if ((Get-FileHash "$weight.tmp" -Algorithm SHA256).Hash -ne $expected) { Remove-Item "$weight.tmp"; throw 'Digest mismatch' }
  Move-Item "$weight.tmp" $weight
}
if ((Get-FileHash $weight -Algorithm SHA256).Hash -ne $expected) { throw 'Digest mismatch' }
$out = Join-Path $root ('results-' + [guid]::NewGuid().ToString())
$env:OMP_NUM_THREADS = '4'
& $python -m demucs --repo $models -n 955717e8 -d cpu --shifts 0 --float32 -o $out $source
Check
Write-Host "Review stems at $out"
