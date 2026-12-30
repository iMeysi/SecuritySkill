#!/usr/bin/env bash
set -uo pipefail

INPUT=$(cat)
if command -v jq >/dev/null 2>&1; then
  FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path // empty')
elif command -v python3 >/dev/null 2>&1; then
  FILE_PATH=$(python3 -c "import sys,json; d=json.loads(sys.stdin.read() or '{}'); print(d.get('tool_input',{}).get('file_path',''))" <<< "$INPUT")
else
  FILE_PATH=""
fi

if [ -z "$FILE_PATH" ]; then
  exit 0
fi

case "$FILE_PATH" in
  *reels-private/config.php|*/config.php|*.env|*.env.*|*.sqlite|*.sqlite-*|*.pem|*.key)
    echo "BLOCKED (PreToolUse): Direct modification or access to secret/production file ($FILE_PATH) is forbidden. Edit config.sample.php with placeholder values instead." >&2
    exit 2
    ;;
esac

exit 0
