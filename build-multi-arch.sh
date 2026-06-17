#!/bin/bash

set -euo pipefail

if [ "$#" -ne 1 ] || [ -z "$1" ]; then
  echo "Usage: $0 <version>" >&2
  exit 1
fi

VERSION="$1"
IMAGE="hackinglab/alpine-python-hl"
PLATFORMS="linux/arm64,linux/amd64"

docker buildx build --platform "$PLATFORMS" -t "$IMAGE:latest" . --push
docker buildx build --platform "$PLATFORMS" -t "$IMAGE:$VERSION" . --push
docker buildx build --platform "$PLATFORMS" -t "$IMAGE:$VERSION.0" . --push
