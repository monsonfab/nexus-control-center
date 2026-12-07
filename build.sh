#!/bin/bash
# Builds Nexus Control Center.app and a zip. Run on macOS or Linux.
set -e
cd "$(dirname "$0")"
V="${1:-04}"
A="dist/NexusControlCenter$V.app"
rm -rf dist && mkdir -p "$A/Contents/MacOS" "$A/Contents/Resources"
cp index.html assets/AppIcon.icns "$A/Contents/Resources/"
cp app/Info.plist "$A/Contents/"
cp app/launch "$A/Contents/MacOS/launch" && chmod +x "$A/Contents/MacOS/launch"
(cd dist && zip -qr "NexusControlCenter$V.zip" "NexusControlCenter$V.app")
echo "Built dist/NexusControlCenter$V.zip"
