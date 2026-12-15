#!/usr/bin/env bash
# Builds the ZIP to upload in OpenAI's dashboard: dist/adneuron-chatgpt-<version>.zip.
# Only files committed to git go in, so stray local files can't ship. The demo video link stays
# out of git: OpenAI's review needs it, so DEMO_RECORDING_URL must be set.
set -euo pipefail
cd "$(dirname "$0")/.."
if [ -z "${DEMO_RECORDING_URL:-}" ]; then
  echo "DEMO_RECORDING_URL is not set: OpenAI's review needs the demo video link." >&2
  exit 1
fi
case "$DEMO_RECORDING_URL" in
  https://*) ;;
  *) echo "DEMO_RECORDING_URL must be an https:// link." >&2; exit 1 ;;
esac
if [ -n "$(git status --porcelain --untracked-files=no -- plugin.json mcp.json assets skills references)" ]; then
  echo "Package files have uncommitted changes; commit them first." >&2
  exit 1
fi
python3 scripts/check-package.py
version=$(python3 -c 'import json; print(json.load(open("plugin.json"))["version"])')
out="dist/adneuron-chatgpt-$version.zip"
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
git archive HEAD plugin.json mcp.json assets skills references | tar -x -C "$stage"
DEMO_RECORDING_URL="$DEMO_RECORDING_URL" python3 - "$stage/plugin.json" <<'PY'
import json, os, sys
path = sys.argv[1]
d = json.load(open(path))
d["extensions"]["com.openai"]["review"]["demo_recording_url"] = os.environ["DEMO_RECORDING_URL"]
with open(path, "w") as f:
    json.dump(d, f, indent=2, ensure_ascii=False)
    f.write("\n")
PY
mkdir -p dist
rm -f "$out"
(cd "$stage" && find . -type f | sed 's#^\./##' | LC_ALL=C sort | zip -q -X -D "$OLDPWD/$out" -@)
echo "$out"
