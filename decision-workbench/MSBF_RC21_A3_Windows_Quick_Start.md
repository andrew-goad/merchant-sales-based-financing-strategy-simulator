# Windows quick start for the MSBF RC21 A3 operator

Start here if you downloaded the RC21 A3 simulator to run a new merchant-financing campaign. Section 1 of the archived `START_HERE.md` contains obsolete A2 and A1 filenames. Use the following two blocks for download verification and extraction. After verification, continue with section 2 of that guide in the same PowerShell window.

## 1. Download the A3 pair and choose your paths

Save both files in the same folder. The checksum file records the expected archive name and SHA-256.

- [MSBF_Portable_Windows_RC21_A3.zip · 342.67 MiB](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/MSBF_Portable_Windows_RC21_A3.zip)
- [MSBF_Portable_Windows_RC21_A3.zip.sha256](https://github.com/andrew-goad/merchant-sales-based-financing-strategy-simulator/releases/download/msbf-research-assets-2026-11/MSBF_Portable_Windows_RC21_A3.zip.sha256)

On 64-bit Windows, open Windows PowerShell 5.1 or PowerShell 7. Install 64-bit CPython 3.11–3.15. Set these paths for your computer before pasting the second block. Choose short, new release and workspace paths outside the PostgreSQL data directory. Use paths without an apostrophe for the release and workspace.

```powershell
$ErrorActionPreference = 'Stop'
$download = Join-Path ([Environment]::GetFolderPath('UserProfile')) 'Downloads'
$release = 'C:\MSBF-A3'
$work = 'C:\MSBF-A3-Work'
$out = 'C:\MSBF-A3-Results'
$desktopRoot = 'C:\MSBF-A3-Workbooks'
$python = (Get-Command python.exe -CommandType Application | Select-Object -First 1).Source
```

If Windows resolves `python.exe` to a Store shortcut or a different Python version, set `$python` to the full path of the installed 64-bit CPython executable.

## 2. Verify the file you downloaded, then extract

This block checks the sidecar filename, the published A3 digest and the actual ZIP bytes before it creates a destination. The packaged verifier then checks the extracted files against the inventory.

```powershell
$zipName = 'MSBF_Portable_Windows_RC21_A3.zip'
$zip = Join-Path $download $zipName
$sidecar = (Get-Content -LiteralPath ($zip + '.sha256') -Raw).Trim()
$record = [regex]::Match($sidecar, '^([a-fA-F0-9]{64})[ \t]+\*?([^\r\n]+)$')
if (-not $record.Success -or $record.Groups[2].Value -cne $zipName) {
    throw "The checksum file must name $zipName."
}
$expected = '1e04cb721eddbec19ffd97afbd80469ac750b148da701344d32b1457f49783f0'
if ($record.Groups[1].Value -ne $expected) { throw 'The sidecar differs from the published A3 checksum.' }
$actual = (Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash.ToLowerInvariant()
if ($actual -ne $expected) { throw 'The downloaded ZIP differs from the published A3 checksum.' }
if ((Test-Path -LiteralPath $release) -or (Test-Path -LiteralPath $work)) {
    throw 'Choose fresh release and workspace paths before extracting.'
}
$null = New-Item -ItemType Directory -Path $work
Expand-Archive -LiteralPath $zip -DestinationPath $release
$check = & $python -I -B (Join-Path $release 'VERIFY_PACKAGE.py')
if ($LASTEXITCODE -ne 0) { throw 'Extracted inventory verification failed.' }
$inventory = ($check -join [Environment]::NewLine) | ConvertFrom-Json
if ($inventory.status -ne 'EXTRACTED_FILES_VERIFIED' -or $inventory.files_checked -ne 1836 -or
    $inventory.inventory_sha256 -ne 'a55fa91b18d95ec6d65b75001de2a8dab68d5efa1ad4c699544852f2bc848261') {
    throw 'The extracted inventory differs from the published A3 inventory.'
}
[ordered]@{
    utc = [DateTime]::UtcNow.ToString('o')
    method = 'Expand-Archive'
    release_root = $release
    expected_sha256 = $expected
    archive_sha256 = $actual
    inventory = $inventory
    status = 'WINDOWS_CLEAN_EXTRACTION_VERIFIED'
} | ConvertTo-Json -Depth 6 | Set-Content -Encoding UTF8 -LiteralPath (Join-Path $work 'WINDOWS_EXTRACTION.json')
"Verified $($inventory.files_checked) A3 files."
```

## 3. Continue with PostgreSQL setup and your first campaign

Expect **Verified 1836 A3 files** and a `WINDOWS_EXTRACTION.json` receipt in the workspace. Open `START_HERE.md` in the extracted release and continue at **2. Bind the installation to the new cluster**. Keep the PowerShell window open so setup can use your paths. The guide covers the required PostgreSQL 17.11 Windows build, its new local cluster, setup, the desktop applications and launching the campaign console. If your host reports an unsigned-script error, the archived guide’s subsection immediately before section 2 explains the host-specific options.

[Follow the illustrated Windows setup and experiment](https://andrew-goad.github.io/merchant-sales-based-financing-strategy-simulator/#750b/experiment)
