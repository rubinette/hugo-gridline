#!/usr/bin/env bash
# Download a Hugo release (standard edition, Linux x86-64) and verify its checksum.
#   scripts/install-hugo.sh 0.158.0 target-folder
set -euo pipefail
version=$1
target=$2
file="hugo_${version}_linux-amd64.tar.gz"
url="https://github.com/gohugoio/hugo/releases/download/v${version}"

mkdir -p "$target"
cd "$target"
curl --silent --show-error --fail --location --retry 3 --remote-name "$url/$file"
curl --silent --show-error --fail --location --retry 3 "$url/hugo_${version}_checksums.txt" | grep "  $file\$" | sha256sum --check
tar -xzf "$file" hugo
rm "$file"
./hugo version
