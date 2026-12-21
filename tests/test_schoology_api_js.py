"""Runs the offline Node tests for the Schoology API Apps Script files."""
import pathlib
import shutil
import subprocess

import pytest

HERE = pathlib.Path(__file__).resolve().parent.parent / "scripts" / "schoology-api"


@pytest.mark.parametrize("name", ["test.cjs", "grades.test.cjs", "comparison-test.cjs", "timer.test.cjs"])
def test_schoology_api_js(name):
    node = shutil.which("node")
    if not node:
        pytest.skip("node not installed")
    result = subprocess.run([node, str(HERE / name)], capture_output=True, text=True, timeout=60)
    assert result.returncode == 0, result.stdout + result.stderr
