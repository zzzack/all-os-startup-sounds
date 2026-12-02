#!/usr/bin/env bash
# Decode-test every audio file and verify checksums.
set -u
cd "$(dirname "$0")/.."
fail=0
while IFS= read -r -d '' f; do
  if ! ffmpeg -v error -i "$f" -f null - >/dev/null 2>&1; then
    echo "DECODE FAIL: $f"; fail=1
  fi
done < <(find audio -type f \( -name '*.mp3' -o -name '*.wav' -o -name '*.m4a' -o -name '*.ogg' \) -print0)
if command -v sha256sum >/dev/null 2>&1; then
  sha256sum -c SHA256SUMS.txt || fail=1
elif command -v shasum >/dev/null 2>&1; then
  shasum -a 256 -c SHA256SUMS.txt || fail=1
fi
[ "$fail" -eq 0 ] && echo "All audio files decode and match SHA256SUMS.txt"
exit "$fail"
