<#
Installs encre for you alone, or updates it: the commands encre and encreui, and an icon in the
Start menu. In PowerShell:

    irm https://raw.githubusercontent.com/MaxDbll/encre/main/install.ps1 | iex

install.ps1 [-Version X.Y.Z] [-Quiet]    the last version, unless told which
install.ps1 -Uninstall                   removes all of it but your settings

For trials, ENCRE_FROM is where the archives are, in place of the releases on GitHub.
#>
param([string]$Version = "", [switch]$Quiet, [switch]$Uninstall)

# In a function, so that half a download does nothing, and that `iex` leaves nothing behind.
function Install-Encre([string]$Version, [bool]$Quiet, [bool]$Uninstall) {
    $ErrorActionPreference = "Stop"
    $ProgressPreference = "SilentlyContinue"
    [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
    $home_ = Join-Path $env:LOCALAPPDATA "Programs\encre"
    $icon = Join-Path ([Environment]::GetFolderPath("Programs")) "encre.lnk"
    function Say($text) { if (-not $Quiet) { Write-Host $text } }

    # The user's own PATH, with its variables as they are written.
    function Edit-Path([bool]$with) {
        $key = [Microsoft.Win32.Registry]::CurrentUser.CreateSubKey("Environment")
        try {
            $now = [string]$key.GetValue("Path", "", "DoNotExpandEnvironmentNames")
            $others = @($now -split ";" | Where-Object { $_ -and $_.TrimEnd("\") -ne $home_ })
            $was = @($now -split ";" | Where-Object { $_.TrimEnd("\") -eq $home_ }).Count -gt 0
            if ($was -eq $with) { return $false }
            $all = if ($with) { $others + $home_ } else { $others }
            $key.SetValue("Path", ($all -join ";"), "ExpandString")
        } finally { $key.Close() }
        # Setting any variable this way tells the programs that are open.
        [Environment]::SetEnvironmentVariable("ENCRE_PATH_CHANGED", "1", "User")
        [Environment]::SetEnvironmentVariable("ENCRE_PATH_CHANGED", $null, "User")
        return $true
    }

    if ($Uninstall) {
        if (-not (Test-Path (Join-Path $home_ "installed"))) { throw "encre: nothing to remove: this script did not install $home_" }
        [void](Edit-Path $false)
        if (Test-Path $icon) { Remove-Item $icon }
        try { Remove-Item -Recurse -Force $home_ } catch { throw "encre: close encre, then try again: $_" }
        Say "encre is removed. Your settings and recent files are still in the encre folders of $env:APPDATA and $env:LOCALAPPDATA."
        return
    }

    if (-not [Environment]::Is64BitOperatingSystem) { throw "encre: a 64-bit Windows is needed" }
    if ($Version -and $Version -notmatch '^\d+\.\d+\.\d+$') { throw "encre: $Version is not a version" }
    if ((Test-Path $home_) -and -not (Test-Path (Join-Path $home_ "encre.exe"))) { throw "encre: $home_ is there and is not encre: move it first" }
    $from = if ($env:ENCRE_FROM) { $env:ENCRE_FROM } else { "https://github.com/MaxDbll/encre/releases" }
    $from = if ($Version) { "$from/download/v$Version" } else { "$from/latest/download" }
    $name = "encre-windows-x86_64.zip"
    $work = Join-Path ([IO.Path]::GetTempPath()) ("encre-" + [Guid]::NewGuid().ToString("N"))
    [void](New-Item -ItemType Directory $work)
    try {
        Say "Downloading encre $Version..."
        $web = New-Object Net.WebClient
        foreach ($file in $name, "$name.sha256") {
            try { $web.DownloadFile("$from/$file", (Join-Path $work $file)) } catch { throw "encre: cannot download $from/$file" }
        }
        $told = ((Get-Content -Raw (Join-Path $work "$name.sha256")) -split '\s+')[0]
        # Not Get-FileHash nor Expand-Archive: Windows' PowerShell does not find them when it is started
        # from a newer one, as the terminal encre runs in may be.
        $sha = [Security.Cryptography.SHA256]::Create()
        $sum = [BitConverter]::ToString($sha.ComputeHash([IO.File]::ReadAllBytes((Join-Path $work $name)))) -replace "-", ""
        if ($sum -ne $told) { throw "encre: the download is damaged: try again" }
        [void][Reflection.Assembly]::LoadWithPartialName("System.IO.Compression.FileSystem")
        [IO.Compression.ZipFile]::ExtractToDirectory((Join-Path $work $name), $work)
        $new = & (Join-Path $work "encre\encre.exe") --version
        if ($LASTEXITCODE -ne 0) { throw "encre: this encre does not run here" }
        if ($Version -and $new -ne "encre $Version") { throw "encre: the archive holds $new, not encre $Version" }
        Set-Content -Encoding ASCII (Join-Path $work "encre\installed") "."

        # Windows keeps a program that runs from being replaced, but not from changing its name.
        [void](New-Item -ItemType Directory -Force $home_)
        Get-ChildItem -Recurse $home_ -Filter "*.before-*" | ForEach-Object { try { Remove-Item -Force $_.FullName } catch { } }
        $source = Join-Path $work "encre"
        $stamp = "before-" + [Guid]::NewGuid().ToString("N").Substring(0, 8)
        $moved = @()
        try {
            foreach ($file in Get-ChildItem -Recurse -File $source) {
                $to = Join-Path $home_ $file.FullName.Substring($source.Length + 1)
                [void](New-Item -ItemType Directory -Force (Split-Path $to))
                if (Test-Path $to) { Move-Item $to "$to.$stamp"; $moved += $to }
                Copy-Item $file.FullName $to
            }
        } catch {
            foreach ($to in $moved) { Move-Item -Force "$to.$stamp" $to }
            throw
        }
        Get-ChildItem -Recurse $home_ -Filter "*.before-*" | ForEach-Object { try { Remove-Item -Force $_.FullName } catch { } }
    } finally { Remove-Item -Recurse -Force $work }

    $link = (New-Object -ComObject WScript.Shell).CreateShortcut($icon)
    $link.TargetPath = Join-Path $home_ "encreui.exe"
    $link.WorkingDirectory = $env:USERPROFILE
    $link.IconLocation = Join-Path $home_ "encre.ico"
    $link.Description = "A small Markdown editor that shows pictures"
    $link.Save()
    $changed = Edit-Path $true
    if (-not (($env:Path -split ";") -contains $home_)) { $env:Path = "$env:Path;$home_" }
    Say "$new is installed: encre [FILE] in the terminal, encreui [FILE] in its window, or its icon in the Start menu."
    if ($changed) { Say "In the terminals already open, the commands come after you open them again." }
}

Install-Encre $Version $Quiet.IsPresent $Uninstall.IsPresent
