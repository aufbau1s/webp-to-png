[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'

$menuLocations = @(
    'HKCU:\Software\Classes\SystemFileAssociations\image\shell\ConvertToPNG',
    'HKCU:\Software\Classes\SystemFileAssociations\.webp\shell\ConvertToPNG'
)

foreach ($menuLocation in $menuLocations) {
    if (Test-Path -LiteralPath $menuLocation) {
        Remove-Item -LiteralPath $menuLocation -Recurse -Force
    }
}

$installDirectory = Join-Path $env:LOCALAPPDATA 'WebpToPngUtility'
if (Test-Path -LiteralPath $installDirectory) {
    Remove-Item -LiteralPath $installDirectory -Recurse -Force
}

Write-Host 'Convert to PNG was uninstalled.' -ForegroundColor Green
