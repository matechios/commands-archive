#!/bin/bash
# Installer fb-build đã chuyển vào fb-build/. File này chỉ để `fb-build upgrade` của bản <= 1.0.4 cài được bản mới.
TOOL_VERSION=1.0.5
set -euo pipefail
tmp="$(mktemp -t fb-build-installer)"
trap 'rm -f "$tmp"' EXIT
curl -fsSL --max-time 30 https://raw.githubusercontent.com/matechios/commands-archive/main/fb-build/fb-build-installer.sh -o "$tmp"
bash "$tmp" "$@"
