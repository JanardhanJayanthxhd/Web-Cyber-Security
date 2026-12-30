import subprocess


def test_dependencies_use_supported_pinned_versions():
    result = subprocess.run(
        ["python", "-m", "pip_audit", "-r", "requirements.txt"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr
