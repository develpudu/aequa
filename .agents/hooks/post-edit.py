#!/usr/bin/env python3
"""PostToolUse auto-formatter for Go files in Aequa."""
import json
import os
import shutil
import subprocess
import sys


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except Exception:
        print("{}")
        return

    if data.get("error"):
        print("{}")
        return

    tool_call = data.get("toolCall", {})
    args = tool_call.get("args", {}) or {}
    path = args.get("Path", "") or ""

    if path.endswith(".go") and os.path.isfile(path) and shutil.which("gofmt"):
        subprocess.run(
            ["gofmt", "-w", path],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )

    print("{}")


if __name__ == "__main__":
    main()
