[CmdletBinding()]
param([switch] $TestInInstance, [switch] $SkipModBuild)

$ErrorActionPreference = 'Stop'
$packRoot = Join-Path $PSScriptRoot 'pack'
$outputDirectory = Join-Path $PSScriptRoot 'dist'

# The distribution archive is named after the DLC version in pack.dc.
$packMetadata = Get-Content -LiteralPath (Join-Path $packRoot 'metadata/pack.dc') -Raw -Encoding UTF8
if ($packMetadata -notmatch '(?m)^version\s*=\s*"([^"]+)"') {
    throw 'pack/metadata/pack.dc must define version.'
}
$dlcVersion = $Matches[1]
$archiveName = "SDBF-DLC3-Tetra-$dlcVersion.zip"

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

# The DLC mod is built from mod/ and added to the archive as mods/<mod_id>-<mod_version>.jar.
$modRoot = Join-Path $PSScriptRoot 'mod'
$modProperties = Get-Content -LiteralPath (Join-Path $modRoot 'gradle.properties') -Encoding UTF8
$modId = (($modProperties | Where-Object { $_ -match '^mod_id=' }) -replace '^mod_id=', '').Trim()
$modVersion = (($modProperties | Where-Object { $_ -match '^mod_version=' }) -replace '^mod_version=', '').Trim()
if (!$modId -or !$modVersion) {
    throw 'mod/gradle.properties must define mod_id and mod_version.'
}
$contentPack = Join-Path $packRoot 'kubejs/contentpacks/sdbf_dlc3_tetra/contentpack.json'
$contentPackVersion = (Get-Content -LiteralPath $contentPack -Raw -Encoding UTF8 | ConvertFrom-Json).version
if ($modVersion -ne $dlcVersion -or $contentPackVersion -ne $dlcVersion) {
    throw "DLC versions differ: pack.dc $dlcVersion, gradle.properties $modVersion, contentpack.json $contentPackVersion."
}
$modJarName = "$modId-$modVersion.jar"
if ("mods/$modJarName" -in $packFiles) {
    throw "Remove pack/mods/$modJarName; the script adds the built mod JAR itself."
}
if (!$SkipModBuild) {
    & (Join-Path $modRoot 'gradlew.bat') -p $modRoot build
    if ($LASTEXITCODE -ne 0) {
        throw 'The DLC mod build failed.'
    }
}
$modJar = Join-Path $modRoot "build/libs/$modJarName"
if (!(Test-Path -LiteralPath $modJar -PathType Leaf)) {
    throw "The DLC mod JAR is missing: $modJar"
}

Add-Type -AssemblyName System.IO.Compression.FileSystem
$modArchive = [System.IO.Compression.ZipFile]::OpenRead($modJar)
try {
    $refmap = $modArchive.GetEntry("$modId.refmap.json")
    if ($null -eq $refmap -or $refmap.Length -eq 0) {
        throw "The DLC mod JAR is missing $modId.refmap.json. Rebuild the mod with gradlew.bat build --rerun-tasks before packaging."
    }
    $refmapReader = [System.IO.StreamReader]::new($refmap.Open())
    try {
        $mappings = (ConvertFrom-Json -InputObject ($refmapReader.ReadToEnd()) -ErrorAction Stop).mappings
        if ($null -eq $mappings -or @($mappings.PSObject.Properties).Count -eq 0) {
            throw "The DLC mod JAR has an empty Mixin reference map. Rebuild the mod with gradlew.bat build --rerun-tasks before packaging."
        }
    } finally {
        $refmapReader.Dispose()
    }
} finally {
    $modArchive.Dispose()
}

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
        [System.IO.Compression.ZipFileExtensions]::CreateEntryFromFile($archive, $modJar, "mods/$modJarName") | Out-Null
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
