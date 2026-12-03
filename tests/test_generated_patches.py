"""Guard: the generated swagger client must carry the SDK's hand patches.

Needs no Timeplus server. If this fails after regenerating the client,
run `python3 scripts/patch_generated.py` (`make gen` does this for you).
"""

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_generated_client_is_patched():
    result = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "patch_generated.py"), "--check"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
