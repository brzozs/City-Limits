#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
image="city-limits:check"
name="city-limits-check-$$"
docker build -t "$image" .
docker run -d --name "$name" -p 127.0.0.1::80 "$image"
apk=''
cleanup() {
  status=$?
  if [ "$status" -ne 0 ]; then docker logs "$name" || true; fi
  if [ -n "$apk" ]; then rm -f "$apk"; fi
  docker rm -f "$name" >/dev/null || true
}
trap cleanup EXIT
address=$(docker port "$name" 80/tcp)
base_url="http://$address"
curl --fail --retry 10 --retry-delay 1 --retry-all-errors --max-time 10 "$base_url/" | grep -F 'City Limits' >/dev/null
apk=$(mktemp)
curl --fail --silent --show-error "$base_url/src.apk" -o "$apk"
test -s "$apk"
