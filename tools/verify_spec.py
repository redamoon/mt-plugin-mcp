"""Shared entry point for the skill, CI and agent Stop hooks."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
MODELS = ("delete.py", "folder_move.py")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stop-hook", action="store_true")
    hook = parser.parse_args().stop_hook
    if hook:
        if json.load(sys.stdin).get("stop_hook_active"):
            return 0
        changes = subprocess.check_output(
            ["git", "status", "--porcelain", "--", "spec", "plugins/MTMCP", "tools/verify_spec.py"],
            cwd=ROOT,
        )
        if not changes:
            return 0

    local_python = ROOT / ".venv-verify-spec/bin/python"
    python = local_python if local_python.exists() else sys.executable
    failed = []
    for model in MODELS:
        result = subprocess.run([python, "-B", ROOT / "spec" / model],
                                capture_output=True, text=True)
        output = result.stdout + result.stderr
        if not hook:
            print(output, end="")
        if result.returncode:
            failed.append(f"{model}\n{output}")
    if hook and failed:
        reason = "verify-spec failed. See spec/README.md.\n" + "\n".join(failed)
        print(json.dumps({"decision": "block", "reason": reason}))
    return int(bool(failed) and not hook)


if __name__ == "__main__":
    sys.exit(main())
