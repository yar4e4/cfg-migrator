import subprocess
from pathlib import Path
import pytest

PROJECT_ROOT = Path(__file__).parent.parent
BINARY = PROJECT_ROOT / "bin" / "migrator"


@pytest.fixture(scope="session")
def ensure_binary():
    if not BINARY.exists():
        print("Building migrator binary...")
        result = subprocess.run(
            ["go", "build", "-o", "bin/migrator", "main.go"],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            print("Build failed:")
            print(result.stderr)
            pytest.fail("Failed to build migrator")
        print("Binary built successfully")
    yield