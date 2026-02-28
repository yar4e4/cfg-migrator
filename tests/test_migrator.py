import subprocess
import yaml
from pathlib import Path
import pytest

from conftest import PROJECT_ROOT, BINARY


def run_migration(old_file_name: str, new_file_name: str):
    old_path = PROJECT_ROOT / "tests" / "data" / old_file_name
    new_path = PROJECT_ROOT / "tests" / "data" / new_file_name

    if not old_path.exists():
        pytest.fail(f"Old config not found: {old_path}")

    if new_path.exists():
        new_path.unlink()

    result = subprocess.run(
        [str(BINARY), str(old_path), str(new_path)],
        capture_output=True,
        text=True,
    )
    return result, new_path


@pytest.mark.usefixtures("ensure_binary")
def test_migration_debug_on():
    result, new_path = run_migration("old_v1.yaml", "migrated_debug.yaml")

    assert result.returncode == 0
    assert "Migration completed" in result.stdout

    with open(new_path) as f:
        data = yaml.safe_load(f)

    assert data["version"] == "2.0"
    assert data["host"] == "api.example.com"
    assert data["port"] == 8080
    assert data["log_level"] == "debug"


@pytest.mark.usefixtures("ensure_binary")
def test_migration_debug_off():
    result, new_path = run_migration("old_v1_no_debug.yaml", "migrated_info.yaml")

    assert result.returncode == 0

    with open(new_path) as f:
        data = yaml.safe_load(f)

    assert data["log_level"] == "info"


@pytest.mark.usefixtures("ensure_binary")
def test_invalid_args_count():
    result = subprocess.run(
        [str(BINARY), "only_one_arg.yaml"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1
    assert "Usage:" in result.stderr