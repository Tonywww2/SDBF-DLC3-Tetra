[CmdletBinding()]
param([switch] $TestInInstance)

$ErrorActionPreference = 'Stop'
$packRoot = Join-Path $PSScriptRoot 'pack'
$outputDirectory = Join-Path $PSScriptRoot 'dist'
$archiveName = 'SDBF-DLC3-Tetra.zip'

if ($TestInInstance) {
    $instanceRoot = Split-Path -Parent $PSScriptRoot
    $instanceConfig = Join-Path $instanceRoot 'config/dlc_manager/config.dc'
    $outputDirectory = Join-Path $instanceRoot 'SDBF_DLC/pack'
    if (!(Test-Path -LiteralPath $instanceConfig -PathType Leaf) -or
        !(Test-Path -LiteralPath $outputDirectory -PathType Container)) {
        throw 'Place the repository in the SDBF instance root to use -TestInInstance.'
    }
    $archiveName = 'SDBF-DLC3-Tetra-dev.zip'
}

$gitFiles = & git -C $packRoot -c core.quotePath=false ls-files --cached --others --exclude-standard -- .
if ($LASTEXITCODE -ne 0) {
    throw 'Git could not list the DLC package files.'
}
$packFiles = @($gitFiles | Sort-Object -Unique | Where-Object {
    (Split-Path $_ -Leaf) -ne '.gitkeep' -and
        (Test-Path -LiteralPath (Join-Path $packRoot $_) -PathType Leaf)
})
if ('metadata/pack.dc' -notin $packFiles) {
    throw 'The DLC package must contain metadata/pack.dc.'
}

Add-Type -AssemblyName System.IO.Compression.FileSystem
New-Item -ItemType Directory -Path $outputDirectory -Force | Out-Null
$archivePath = Join-Path $outputDirectory $archiveName
$temporaryPath = Join-Path $outputDirectory ".$archiveName.$([guid]::NewGuid()).tmp"

try {
    $archive = [System.IO.Compression.ZipFile]::Open($temporaryPath, 'Create')
    try {
        foreach ($relativePath in $packFiles) {
            $source = Join-Path $packRoot $relativePath
            [System.IO.Compression.ZipFileExtensions]::CreateEntryFromFile($archive, $source, $relativePath) | Out-Null
        }
    } finally {
        $archive.Dispose()
    }
    Move-Item -LiteralPath $temporaryPath -Destination $archivePath -Force
} finally {
    if (Test-Path -LiteralPath $temporaryPath -PathType Leaf) {
        Remove-Item -LiteralPath $temporaryPath
    }
}

Write-Output $archivePath
