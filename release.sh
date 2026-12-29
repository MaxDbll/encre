#!/bin/sh
# Builds dist/encre-linux-x86_64.tar.gz, the archive of a release: release.sh
# It holds what runs encre, and the licenses of what is built into it. The program is built with
# musl and needs no library, so that it runs on any Linux. Podman fetches musl once, into .musl.
set -e
cd "$(dirname "$(realpath "$0")")"
blood=$(realpath "$(command -v blood || echo "$HOME/.blood/bin/blood")")
name=encre-linux-x86_64
musl=$PWD/.musl
if [ ! -e "$musl/usr/lib/x86_64-linux-musl/libc.a" ]; then
    mkdir -p "$musl"
    podman run --rm -v "$musl:/out:z" docker.io/library/debian:12-slim sh -c \
        'cd /tmp && apt-get update -qq && apt-get download -qq musl-dev && dpkg -x musl-dev_*.deb /out'
fi
rm -rf dist
mkdir -p dist/encre/window dist/encre/licenses
BLOOD_MUSL_SYSROOT=$musl "$blood" build --target x86_64-unknown-linux-musl -o dist/encre/encre
cp encre-window README.md LICENSE dist/encre/
cp window/kitty.conf window/encre.svg dist/encre/window/
for f in LICENSE THIRD-PARTY-NOTICES.md UNICODE-LICENSE.txt; do cp "$(dirname "$blood")/$f" "dist/encre/licenses/blood-$f"; done
cp "$musl/usr/share/doc/musl-dev/copyright" dist/encre/licenses/musl-COPYRIGHT
chmod 755 dist/encre/encre dist/encre/encre-window
tar --sort=name --owner=0 --group=0 --numeric-owner --mtime="@$(git log -1 --format=%ct)" -C dist -czf "dist/$name.tar.gz" encre
(cd dist && sha256sum "$name.tar.gz" > "$name.tar.gz.sha256")
rm -rf dist/encre
ls -l dist
