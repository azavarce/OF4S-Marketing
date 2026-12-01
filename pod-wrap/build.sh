#!/bin/bash
# Rebuild all pod-wrap print files (with and without CTA) and trim pages to exact size.
set -e; cd "$(dirname "$0")"
node build.js && CTA=1 node build.js
for f in pod-side-FULL*PRINT.pdf; do python3 fixbox.py "$f" 78.8 94.6; done
for f in pod-side-decal*PRINT.pdf; do python3 fixbox.py "$f" 73 30; done
