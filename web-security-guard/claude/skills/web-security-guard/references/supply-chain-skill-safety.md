# Agent Skill Supply-Chain Hygiene (OWASP Agentic Skills Top 10 — 2026)

Skills execute with your local developer privileges. Before installing or updating any external skill:

1. **Read Every File First:** Inspect `SKILL.md`, all `references/`, and especially any executable scripts (`.sh`, `.py`, `.js`) for hidden `curl | sh`, base64 payloads, exfiltration URLs, or prompt-injection directives.
2. **Prefer Text-Only Skills + Local Auditable Hooks:** Never blindly execute remote binaries or auto-downloading scripts embedded in third-party skills.
3. **Audit `allowed-tools`:** A security-review skill should not request unrestricted shell/network exfiltration capabilities.
4. **Vendor & Pin Versions:** Commit reviewed skills directly into your project's `.claude/skills/` or `.cursor/skills/` directory and disable blind auto-updates from third-party marketplaces (prevents update-drift / rug-pull attacks).
5. **Keep Real Secrets Out of the Agent Workspace:** Never place production `reels-private/config.php` or `.env` with live tokens inside the working directory accessible to an AI agent; use `permissions.deny` + `PreToolUse` hooks + `/sandbox`.
