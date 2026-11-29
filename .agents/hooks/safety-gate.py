#!/usr/bin/env python3
"""PreToolUse safety gate for Aequa."""
import json
import os
import re
import subprocess
import sys


def out(decision: str, reason: str = "") -> None:
    payload = {"decision": decision}
    if reason:
        payload["reason"] = reason
    print(json.dumps(payload))
    sys.exit(0)


def check_file_tool(args: dict, cwd: str) -> None:
    path = args.get("Path", "") or ""
    norm = os.path.normpath(path)
    base = os.path.basename(norm)

    # 1. Never write secrets files
    if base in {".dev.vars", ".env"} or base.startswith(".dev.vars.") or (
        base.startswith(".env.") and base != ".env.example"
    ):
        out("deny", f"Bloqueado: no se permite escribir archivos de secretos ({base}).")

    if base.endswith((".pem", ".key")):
        out("deny", f"Bloqueado: no se permite escribir claves privadas ({base}).")

    # 2. Warn/ask before editing an already-committed D1 migration
    if "/internal/db/migrations/" in norm and norm.endswith(".sql") and os.path.exists(norm):
        try:
            res = subprocess.run(
                ["git", "-C", cwd, "ls-files", "--error-unmatch", norm],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
            )
            if res.returncode == 0:
                out(
                    "ask",
                    f"La migración D1 '{base}' ya está versionada en Git. Según AGENTS.md no debe editarse si ya fue aplicada.",
                )
        except Exception:
            pass


def check_run_command(args: dict) -> None:
    cmd = args.get("CommandLine", "") or ""

    # Block forcing secrets into git
    if re.search(r"\bgit\s+add\b.*(\.dev\.vars|\B\.env\b|--force|-f\b)", cmd):
        out("deny", "Bloqueado: no se permite agregar archivos de secretos o usar git add -f.")

    # Always confirm remote D1 migrations or production deploys
    if re.search(r"\bwrangler\s+(d1\s+migrations\s+apply\b.*--remote|deploy\b(?!.*--dry-run))", cmd):
        out("force_ask", "Confirmación requerida antes de ejecutar migraciones remotas o deploy en Cloudflare.")


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except Exception:
        out("allow")

    tool_call = data.get("toolCall", {})
    name = tool_call.get("name", "")
    args = tool_call.get("args", {}) or {}
    cwd = data.get("cwd", "") or os.getcwd()

    if name in {"write_file", "edit_file"}:
        check_file_tool(args, cwd)
    elif name == "run_command":
        check_run_command(args)

    out("allow")


if __name__ == "__main__":
    main()
