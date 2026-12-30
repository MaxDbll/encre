#!/bin/sh
# Builds the archive of a release for this system, in dist: release.sh
#
# It holds encre for the terminal, encre in its window, their installer, and the licenses of what is
# built into them. On Linux, the program of the terminal is built with musl and needs no library, so
# that it runs anywhere; the window needs the C library of this system or a newer one, so GitHub
# builds it on an old one. What the build needs besides is fetched once, into .musl and .wgpu.
set -e
cd "$(dirname "$(realpath "$0")")"
blood=$(realpath "$(command -v blood || echo "$HOME/.blood/bin/blood")")
version=$(sed -n 's/^pub const VERSION: str = "\(.*\)"$/\1/p' editor.blood)
rm -rf dist
mkdir -p dist/encre/window dist/encre/licenses
cp encreui encre-window install.sh README.md LICENSE dist/encre/
cp window/kitty.conf window/encre.svg dist/encre/window/
for f in LICENSE THIRD-PARTY-NOTICES.md UNICODE-LICENSE.txt; do
    # Beside the program or one folder up, as its archive or its own installer put them.
    for from in "$(dirname "$blood")" "$(dirname "$blood")/.."; do [ ! -e "$from/$f" ] || cp "$from/$f" "dist/encre/licenses/blood-$f"; done
    [ -e "dist/encre/licenses/blood-$f" ] || { echo "release.sh: $f of Blood is missing" >&2; exit 1; }
done

if [ "$(uname -s)" = Darwin ]; then
    name=encre-macos-arm64
    "$blood" build -o dist/encre/encre
    app=dist/encre/encre.app/Contents
    mkdir -p "$app/MacOS" "$app/Resources"
    (cd desktop && "$blood" build -o "../$app/MacOS/encre-desktop")
    cp window/encre.icns "$app/Resources/"
    sed "s/VERSION/$version/" window/Info.plist > "$app/Info.plist"
    plutil -lint -s "$app/Info.plist"
else
    name=encre-linux-x86_64
    # Runs on processors without AVX2 too.
    export BLOOD_CPU=x86-64
    musl=$PWD/.musl
    if [ ! -e "$musl/usr/lib/x86_64-linux-musl/libc.a" ]; then
        mkdir -p "$musl"
        get='cd /tmp && apt-get update -qq && apt-get download -qq musl-dev && dpkg -x musl-dev_*.deb'
        if command -v apt-get >/dev/null; then sudo sh -c "$get $musl"
        else podman run --rm -v "$musl:/out:z" docker.io/library/debian:12-slim sh -c "$get /out"; fi
    fi
    # The library that draws the window.
    wgpu=$PWD/.wgpu tag=v29.0.1.1
    if [ ! -e "$wgpu/lib/libwgpu_native.so" ]; then
        mkdir -p "$wgpu"
        curl -fsSL --retry 3 -o "$wgpu/wgpu.zip" "https://github.com/gfx-rs/wgpu-native/releases/download/$tag/wgpu-linux-x86_64-release.zip"
        echo "95a4d90c071005a98d03eab348beaa6b07e16eb00d1dcdb9f8348f75eb97ec5a  $wgpu/wgpu.zip" | sha256sum -c --quiet
        unzip -q "$wgpu/wgpu.zip" -d "$wgpu"
        for f in MIT APACHE; do curl -fsSL --retry 3 -o "$wgpu/LICENSE.$f" "https://raw.githubusercontent.com/gfx-rs/wgpu-native/$tag/LICENSE.$f"; done
    fi
    mkdir -p "$wgpu/bin"
    # The program looks for it beside itself.
    printf '#!/bin/sh\nexec clang -DUI_LINUX_HAS_WGPU=1 -I"%s/include" -L"%s/lib" -Wl,-rpath,'\''$ORIGIN'\'' "$@"\n' "$wgpu" "$wgpu" > "$wgpu/bin/wgpu-clang"
    chmod +x "$wgpu/bin/wgpu-clang"
    BLOOD_MUSL_SYSROOT=$musl "$blood" build --target x86_64-unknown-linux-musl -o dist/encre/encre
    (cd desktop && BLOOD_CC=$wgpu/bin/wgpu-clang "$blood" build -o ../dist/encre/encre-desktop)
    cp "$wgpu/lib/libwgpu_native.so" dist/encre/
    cp "$wgpu/LICENSE.MIT" dist/encre/licenses/wgpu-native-LICENSE.MIT
    cp "$wgpu/LICENSE.APACHE" dist/encre/licenses/wgpu-native-LICENSE.APACHE
    cp "$musl/usr/share/doc/musl-dev/copyright" dist/encre/licenses/musl-COPYRIGHT
fi

if [ "$(dist/encre/encre --version)" != "encre $version" ]; then echo "release.sh: this is not encre $version" >&2; exit 1; fi
if tar --version | grep -q GNU; then
    tar --sort=name --owner=0 --group=0 --numeric-owner --mtime="@$(git log -1 --format=%ct)" -C dist -czf "dist/$name.tar.gz" encre
else
    # Without the names and the extended attributes of this Mac.
    COPYFILE_DISABLE=1 tar --uid 0 --gid 0 --uname '' --gname '' --no-xattrs -C dist -czf "dist/$name.tar.gz" encre
fi
(cd dist && if command -v sha256sum >/dev/null; then sha256sum "$name.tar.gz"; else shasum -a 256 "$name.tar.gz"; fi > "$name.tar.gz.sha256")
rm -rf dist/encre
ls -l dist
