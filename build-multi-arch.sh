#!/bin/bash

set -euo pipefail

if [ "$#" -ne 1 ] || [ -z "$1" ]; then
  echo "Usage: $0 <version>" >&2
  exit 1
fi

VERSION="$1"
IMAGE="hackinglab/alpine-python-hl"
PLATFORMS="linux/arm64,linux/amd64"

docker buildx build --pull --no-cache --platform "$PLATFORMS" \
  -t "$IMAGE:latest" -t "$IMAGE:$VERSION" -t "$IMAGE:$VERSION.0" --push .
