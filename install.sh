#!/bin/sh
# Installs encre for you alone, or updates it: the commands encre and encreui, and an icon.
#
#   curl -fsSL https://raw.githubusercontent.com/MaxDbll/encre/main/install.sh | sh
#
# install.sh [--version X.Y.Z] [--quiet]   the last version, unless told which
# install.sh --uninstall                   removes all of it but your settings
#
# For trials, ENCRE_FROM is where the archives are, in place of the releases on GitHub.
set -eu

say() { [ -n "$quiet" ] || printf '%s\n' "$*"; }
stop() { printf 'encre: %s\n' "$*" >&2; exit 1; }

# The file of the shell that sets PATH.
profile() {
    case "$(basename "${SHELL:-sh}")-$system" in
    zsh-Darwin) echo "$HOME/.zprofile" ;;
    zsh-*) echo "$HOME/.zshrc" ;;
    bash-Darwin) echo "$HOME/.bash_profile" ;;
    bash-*) echo "$HOME/.bashrc" ;;
    fish-*) echo "${XDG_CONFIG_HOME:-$HOME/.config}/fish/conf.d/encre.fish" ;;
    *) echo "$HOME/.profile" ;;
    esac
}

refresh_menu() {
    if command -v update-desktop-database >/dev/null; then update-desktop-database "$data/applications" 2>/dev/null || :; fi
}

uninstall() {
    [ -e "$home/installed" ] || stop "nothing to remove: this script did not install $home"
    for name in encre encreui encre-window; do
        case "$(readlink "$bin/$name" || :)" in "$home"/*) rm -f "$bin/$name" ;; esac
    done
    if [ -f "$home/app" ]; then
        app=$(cat "$home/app")
        [ ! -e "$app/Contents/Resources/installed" ] || rm -rf "$app"
    fi
    if [ -f "$data/applications/encre.desktop" ] && grep -qF "$home/" "$data/applications/encre.desktop"; then
        rm -f "$data/applications/encre.desktop"
        refresh_menu
    fi
    rm -rf "$home"
    say "encre is removed. Your settings and recent files are still in ~/.config/encre and ~/.local/state/encre."
    if grep -qs '# added by encre$' "$(profile)"; then say "$(profile) still has a line that ends with \"added by encre\": remove it if nothing else needs $bin."; fi
}

fetch() {
    if command -v curl >/dev/null; then curl -fsSL --retry 2 --connect-timeout 15 -o "$2" "$1"
    elif command -v wget >/dev/null; then wget -q -O "$2" "$1"
    else stop "curl is needed"; fi || stop "cannot download $1"
}

# Puts a command in place. One that is not from here is kept under another name.
command_for() {
    case "$(readlink "$bin/$1" || :)" in
    "$home"/*) ;;
    *) if [ -e "$bin/$1" ] || [ -L "$bin/$1" ]; then
        mv "$bin/$1" "$bin/$1.before"
        say "Another $1 was there: it is now $bin/$1.before"
    fi ;;
    esac
    ln -sfn "$home/$1" "$bin/$1"
}

main() {
    quiet= version= remove=
    while [ $# -gt 0 ]; do
        case "$1" in
        --version) [ $# -gt 1 ] || stop "--version needs a number"; version=$2; shift ;;
        --quiet) quiet=yes ;;
        --uninstall) remove=yes ;;
        *) stop "usage: install.sh [--version X.Y.Z] [--quiet] [--uninstall]" ;;
        esac
        shift
    done
    system=$(uname -s) machine=$(uname -m)
    data=${XDG_DATA_HOME:-$HOME/.local/share}
    home=$data/encre bin=$HOME/.local/bin
    # Beside what it installed, it goes on there.
    if [ "$(basename "$0")" = install.sh ] && [ -f "$(dirname "$0")/installed" ]; then
        home=$(cat "$(dirname "$0")/installed") data=$(dirname "$home")
    fi
    if [ -n "$remove" ]; then uninstall; return; fi

    # A shell under Rosetta says x86_64 on an Apple chip.
    if [ "$system" = Darwin ] && [ "$(sysctl -n hw.optional.arm64 2>/dev/null)" = 1 ]; then machine=arm64; fi
    case "$system-$machine" in
    Linux-x86_64) name=encre-linux-x86_64 ;;
    Darwin-arm64)
        name=encre-macos-arm64
        [ "$(sw_vers -productVersion | cut -d. -f1)" -ge 15 ] || stop "macOS 15 or newer is needed" ;;
    *) stop "there is no encre ready to run for $system on $machine. It can be built from the source: https://github.com/MaxDbll/encre" ;;
    esac
    from=${ENCRE_FROM:-https://github.com/MaxDbll/encre/releases}
    case "$version" in
    "") from=$from/latest/download ;;
    *[!0-9.]*) stop "$version is not a version" ;;
    *) from=$from/download/v$version ;;
    esac
    # Only what is encre is replaced.
    if [ -e "$home" ] && [ ! -x "$home/encre" ]; then stop "$home is there and is not encre: move it first"; fi

    mkdir -p "$data" "$bin"
    # Beside its place, so that the last step is only a change of name.
    work=$(mktemp -d "$data/.encre-XXXXXX")
    trap 'rm -rf "$work"' EXIT
    trap 'exit 1' INT TERM
    say "Downloading encre${version:+ $version}…"
    fetch "$from/$name.tar.gz" "$work/$name.tar.gz"
    fetch "$from/$name.tar.gz.sha256" "$work/$name.tar.gz.sha256"
    (cd "$work" && if command -v sha256sum >/dev/null; then sha256sum -c "$name.tar.gz.sha256"; else shasum -a 256 -c "$name.tar.gz.sha256"; fi) >/dev/null 2>&1 ||
        stop "the download is damaged: try again"
    tar -xzf "$work/$name.tar.gz" -C "$work"
    new=$("$work/encre/encre" --version) || stop "this encre does not run here"
    [ -z "$version" ] || [ "$new" = "encre $version" ] || stop "the archive holds $new, not encre $version"
    printf '%s\n' "$home" > "$work/encre/installed"
    if [ "$system" = Darwin ]; then
        app=$HOME/Applications/encre.app
        printf '%s\n' "$home" > "$work/encre/encre.app/Contents/Resources/installed"
        printf '%s\n' "$app" > "$work/encre/app"
        mkdir -p "$HOME/Applications"
        if [ -e "$app" ] && [ ! -e "$app/Contents/Resources/installed" ]; then stop "$app is there and is not from this script: move it first"; fi
        if [ -e "$app" ]; then mv "$app" "$work/app-before"; fi
        mv "$work/encre/encre.app" "$app"
    fi
    if [ -e "$home" ]; then mv "$home" "$work/before"; fi
    mv "$work/encre" "$home" || { [ ! -e "$work/before" ] || mv "$work/before" "$home"; stop "cannot write in $data"; }

    command_for encre
    command_for encreui
    if [ "$system" = Linux ]; then
        command_for encre-window
        mkdir -p "$data/applications"
        cat > "$data/applications/encre.desktop" <<END
[Desktop Entry]
Type=Application
Name=encre
GenericName=Text editor
GenericName[fr]=Éditeur de texte
Comment=A small Markdown editor that shows pictures
Comment[fr]=Petit éditeur Markdown, avec les images
Exec="$home/encreui" %f
Icon=$home/window/encre.svg
Terminal=false
Categories=Utility;TextEditor;
MimeType=text/plain;text/markdown;
StartupWMClass=encre
END
        refresh_menu
        missing=$(ldd "$home/encre-desktop" 2>/dev/null | awk '/not found/ { printf " %s", $1 }')
        [ -z "$missing" ] || say "encreui needs libraries that are not here:$missing. encre works without them."
    fi
    say "$new is installed: encre [FILE] in the terminal, encreui [FILE] in its window, or its icon."
    case ":$PATH:" in
    *":$bin:"*) ;;
    *)
        file=$(profile)
        if ! grep -qs '# added by encre$' "$file"; then
            mkdir -p "$(dirname "$file")"
            case "$file" in
            *.fish) printf 'fish_add_path "%s" # added by encre\n' "$bin" >> "$file" ;;
            *) printf '\nexport PATH="%s:$PATH" # added by encre\n' "$bin" >> "$file" ;;
            esac
        fi
        say "Open a new terminal first: the commands are in $bin, which $file now adds to your PATH." ;;
    esac
}

# All at once, so that half a download does nothing.
main "$@"
