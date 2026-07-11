[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'

$installDirectory = Join-Path $env:LOCALAPPDATA 'WebpToPngUtility'
$sourceScript = Join-Path $PSScriptRoot 'convert_to_png.py'

if (-not (Test-Path -LiteralPath $sourceScript)) {
    throw "convert_to_png.py must be in the same folder as install.ps1."
}

$pythonCommand = Get-Command python.exe -ErrorAction SilentlyContinue
if (-not $pythonCommand) {
    throw 'Python for Windows was not found. Install Python 3 and try again.'
}

& $pythonCommand.Source -c 'from PIL import Image' 2>$null
if ($LASTEXITCODE -ne 0) {
    throw 'Pillow is required. Run: python -m pip install Pillow'
}

$pythonwPath = Join-Path (Split-Path -Parent $pythonCommand.Source) 'pythonw.exe'
if (-not (Test-Path -LiteralPath $pythonwPath)) {
    throw 'pythonw.exe was not found beside python.exe. Repair your Python installation and try again.'
}

New-Item -ItemType Directory -Path $installDirectory -Force | Out-Null
$installedScript = Join-Path $installDirectory 'convert_to_png.py'
Copy-Item -LiteralPath $sourceScript -Destination $installedScript -Force

$menuLocations = @(
    'HKCU:\Software\Classes\SystemFileAssociations\image\shell\ConvertToPNG',
    'HKCU:\Software\Classes\SystemFileAssociations\.webp\shell\ConvertToPNG'
)

$command = ('"{0}" "{1}" "%1"' -f $pythonwPath, $installedScript)
foreach ($menuLocation in $menuLocations) {
    New-Item -Path $menuLocation -Force | Out-Null
    Set-Item -Path $menuLocation -Value 'Convert to PNG'
    New-ItemProperty -Path $menuLocation -Name 'Icon' -Value 'imageres.dll,-72' -PropertyType String -Force | Out-Null
    $commandKey = Join-Path $menuLocation 'command'
    New-Item -Path $commandKey -Force | Out-Null
    Set-Item -Path $commandKey -Value $command
}

Write-Host 'Installed successfully.' -ForegroundColor Green
Write-Host 'Right-click an image and choose "Convert to PNG".'
Write-Host 'On Windows 11, the command may be under "Show more options".'
