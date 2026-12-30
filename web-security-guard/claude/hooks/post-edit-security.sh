#!/usr/bin/env bash
set -uo pipefail

INPUT=$(cat)
if command -v jq >/dev/null 2>&1; then
  FILE_PATH=$(echo "$INPUT" | jq -r '.tool_input.file_path // empty')
elif command -v python3 >/dev/null 2>&1; then
  FILE_PATH=$(python3 -c "import sys,json; d=json.loads(sys.stdin.read() or '{}'); print(d.get('tool_input',{}).get('file_path',''))" <<< "$INPUT")
else
  exit 0
fi

if [ -z "$FILE_PATH" ] || [ ! -f "$FILE_PATH" ]; then
  exit 0
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Delegate to cross-platform Python deterministic checker if python3 is available
if command -v python3 >/dev/null 2>&1 && [ -f "$SCRIPT_DIR/post-edit-security.py" ]; then
  python3 "$SCRIPT_DIR/post-edit-security.py" --file "$FILE_PATH"
  PY_RC=$?
  if [ "$PY_RC" -ne 0 ]; then
    exit 2
  fi
fi

# Run Semgrep CLI when installed for AST-level SAST
case "$FILE_PATH" in
  *.php)
    if command -v php >/dev/null 2>&1; then
      if ! PHP_LINT=$(php -l "$FILE_PATH" 2>&1); then
        echo "PHP syntax error in $FILE_PATH:" >&2
        echo "$PHP_LINT" >&2
        exit 2
      fi
    fi
    if command -v semgrep >/dev/null 2>&1; then
      if ! SG_OUT=$(semgrep scan --config p/php --config p/owasp-top-ten --config p/secrets --error --quiet "$FILE_PATH" 2>&1); then
        echo "Semgrep security finding in $FILE_PATH — fix before continuing:" >&2
        echo "$SG_OUT" >&2
        exit 2
      fi
    fi
    ;;
  *.js|*.mjs)
    if command -v semgrep >/dev/null 2>&1; then
      if ! SG_OUT=$(semgrep scan --config p/javascript --config p/owasp-top-ten --config p/secrets --error --quiet "$FILE_PATH" 2>&1); then
        echo "Semgrep security finding in $FILE_PATH — fix before continuing:" >&2
        echo "$SG_OUT" >&2
        exit 2
      fi
    fi
    ;;
esac

exit 0
