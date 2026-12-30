#!/usr/bin/env python3
"""
Deterministic, zero-dependency PostToolUse / afterFileEdit security scanner
for Vanilla PHP, Vanilla JS, HTML, and Apache .htaccess.
Works on Linux, macOS, Windows, and WSL2 without requiring jq or Semgrep.
Exits with code 2 and writes findings to stderr so Claude Code / agents must fix them.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

PHP_RULES = [
    ("PHP_EVAL_EXEC", r"(?<!->)(?<!::)\b(eval|assert|shell_exec|exec|system|passthru|proc_open|popen)\s*\(",
     "Dangerous code/command execution sink detected. Remove or strictly justify and sandbox."),
    ("PHP_UNSERIALIZE", r"\bunserialize\s*\(",
     "Unsafe unserialize() detected (PHP Object Injection). Use json_decode() instead."),
    ("PHP_EXTRACT", r"\bextract\s*\(",
     "extract() can overwrite variables from untrusted arrays. Read explicit keys instead."),
    ("PHP_TLS_DISABLED", r"CURLOPT_SSL_VERIFYPEER\s*=>\s*(false|0)\b|CURLOPT_SSL_VERIFYHOST\s*=>\s*(false|0)\b",
     "TLS certificate verification disabled in cURL. Keep VERIFYPEER=true and VERIFYHOST=2."),
    ("PHP_DISPLAY_ERRORS", r"ini_set\s*\(\s*['\"]display_errors['\"]\s*,\s*['\"]?1['\"]?\s*\)",
     "display_errors enabled in code. Turn off error display in production to avoid information leaks."),
    ("PHP_DYNAMIC_INCLUDE", r"\b(include|require)(_once)?\s*\(?\s*\$_(GET|POST|REQUEST|COOKIE)",
     "Dynamic file inclusion from user input (LFI/RFI). Use fixed paths only."),
    ("PHP_SQL_INTERP", r"->\s*(query|exec)\s*\(\s*[\"'][^\"']*\$_(GET|POST|REQUEST|COOKIE)",
     "Potential SQL injection: untrusted superglobal interpolated into SQL. Use PDO::prepare()."),
]

JS_HTML_RULES = [
    ("DOM_XSS_INNERHTML", r"\.(innerHTML|outerHTML)\s*=",
     "Direct innerHTML/outerHTML assignment risks DOM XSS. Use textContent or document.createElement()."),
    ("DOM_XSS_INSERT_ADJ", r"\.insertAdjacentHTML\s*\(",
     "insertAdjacentHTML() risks DOM XSS. Use DOM creation APIs or DOMPurify."),
    ("DOM_XSS_DOC_WRITE", r"\bdocument\.write(ln)?\s*\(",
     "document.write() risks DOM XSS. Use safe DOM manipulation."),
    ("JS_EVAL", r"(?<!\.)\beval\s*\(|\bnew\s+Function\s*\(",
     "Dynamic code execution (eval / new Function) detected."),
    ("JS_INLINE_HANDLER", r"\bon(click|load|error|mouseover|focus|submit)\s*=\s*['\"]",
     "Inline HTML event handler breaks strict CSP. Use addEventListener() in external JS."),
]

HTACCESS_RULES = [
    ("HTACCESS_INDEXES", r"^\s*Options\s+[^\n]*\+Indexes\b",
     "Directory listing (+Indexes) enabled. Use Options -Indexes."),
    ("HTACCESS_DEPRECATED_XXSS", r"X-XSS-Protection\s+[\"']?1\s*;\s*mode=block",
     "Deprecated X-XSS-Protection: 1; mode=block detected. Use X-XSS-Protection \"0\" + strict CSP."),
]

SECRET_RULES = [
    ("SECRET_PRIVATE_KEY", r"-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----",
     "Private key material detected in source file."),
    ("SECRET_AWS_KEY", r"\bAKIA[0-9A-Z]{16}\b",
     "Potential AWS Access Key ID detected in source file."),
    ("SECRET_CF_TOKEN_LITERAL", r"['\"]api_token['\"]\s*=>\s*['\"][A-Za-z0-9_-]{35,}['\"]",
     "Possible hardcoded Cloudflare API token detected. Keep real secrets in reels-private/config.php only."),
]


def extract_file_path_from_stdin() -> str:
    if sys.stdin.isatty():
        return ""
    raw = sys.stdin.read().strip()
    if not raw:
        return ""
    try:
        data = json.loads(raw)
        return (
            data.get("tool_input", {}).get("file_path")
            or data.get("file_path")
            or ""
        )
    except json.JSONDecodeError:
        return ""


def scan_file(path: Path) -> list[str]:
    findings = []
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return findings

    name = path.name.lower()
    suffix = path.suffix.lower()

    active_rules = list(SECRET_RULES)
    if suffix == ".php":
        active_rules.extend(PHP_RULES)
    elif suffix in {".js", ".mjs", ".html", ".htm"}:
        active_rules.extend(JS_HTML_RULES)
    elif name == ".htaccess" or ".htaccess" in name:
        active_rules.extend(HTACCESS_RULES)

    lines = text.splitlines()
    for rule_id, pattern, message in active_rules:
        regex = re.compile(pattern, re.IGNORECASE)
        for idx, line in enumerate(lines, start=1):
            # Ignore obvious comments for regex matches
            stripped = line.strip()
            if stripped.startswith("//") or stripped.startswith("#") or stripped.startswith("*"):
                continue
            if regex.search(line):
                findings.append(f"[{rule_id}] {path}:{idx} — {message}")

    # Extra structural check for PHP cURL missing timeout
    if suffix == ".php" and "curl_init" in text:
        if "CURLOPT_TIMEOUT" not in text:
            findings.append(
                f"[PHP_CURL_NO_TIMEOUT] {path} — curl_init() used without CURLOPT_TIMEOUT / CURLOPT_CONNECTTIMEOUT."
            )

    # Run php -l if invoked standalone on Windows/cross-platform
    if suffix == ".php" and os.name == "nt":
        try:
            proc = subprocess.run(
                ["php", "-l", str(path)],
                capture_output=True,
                text=True,
                timeout=10,
            )
            if proc.returncode != 0:
                findings.append(f"[PHP_SYNTAX] {path} — {proc.stdout.strip()} {proc.stderr.strip()}")
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass

    return findings


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", dest="file_path", default="")
    args = parser.parse_args()

    file_path = args.file_path or extract_file_path_from_stdin()
    if not file_path:
        return 0

    path = Path(file_path)
    if not path.is_file():
        return 0

    # Block secret files if accidentally called on them
    low = str(path).replace("\\", "/").lower()
    if low.endswith("reels-private/config.php") or low.endswith(".env"):
        print(f"BLOCKED: Do not modify secret file {path}.", file=sys.stderr)
        return 2

    findings = scan_file(path)
    if findings:
        print("Web Security Guard (PostToolUse) found issues — fix before proceeding:", file=sys.stderr)
        for item in findings:
            print("  - " + item, file=sys.stderr)
        return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
