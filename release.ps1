<#
Builds the archive of a release for Windows, in dist: release.ps1
It holds encre for the terminal, encre in its window, their installer, and the licenses of what is
built into them. What it holds stays in dist\encre too, for the trials.
#>
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$name = "encre-windows-x86_64.zip"
$version = [regex]::Match((Get-Content -Raw editor.blood), '(?m)^pub const VERSION: str = "(.*)"').Groups[1].Value
if (Test-Path dist) { Remove-Item -Recurse -Force dist }
[void](New-Item -ItemType Directory dist\encre\licenses)
$to = Join-Path $PSScriptRoot "dist\encre"
blood build -o "$to\encre.exe"
if ($LASTEXITCODE) { throw "encre does not build" }
Push-Location desktop
try { blood build -o "$to\encreui.exe" } finally { Pop-Location }
if ($LASTEXITCODE) { throw "the window does not build" }
Copy-Item install.ps1, README.md, LICENSE, desktop\encre.ico $to
# Both need it, and a new Windows does not have it. Microsoft lets programs bring it along.
$crt = Get-ChildItem "$env:ProgramFiles\Microsoft Visual Studio\*\*\VC\Redist\MSVC\*\x64\Microsoft.VC*.CRT\vcruntime140.dll" | Sort-Object FullName | Select-Object -Last 1
if (-not $crt) { throw "vcruntime140.dll of Visual Studio is missing" }
Copy-Item $crt $to
$blood = Split-Path (Get-Command blood).Source
foreach ($f in "LICENSE", "THIRD-PARTY-NOTICES.md", "UNICODE-LICENSE.txt") {
    $from = @("$blood\$f", "$blood\..\$f") | Where-Object { Test-Path $_ } | Select-Object -First 1
    if (-not $from) { throw "$f of Blood is missing" }
    Copy-Item $from "$to\licenses\blood-$f"
}
if ((& "$to\encre.exe" --version) -ne "encre $version") { throw "this is not encre $version" }
Compress-Archive $to "dist\$name"
"$((Get-FileHash "dist\$name" -Algorithm SHA256).Hash.ToLower())  $name" | Set-Content -Encoding ASCII "dist\$name.sha256"
Get-ChildItem dist
