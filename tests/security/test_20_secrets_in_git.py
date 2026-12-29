import subprocess
from pathlib import Path


def test_repository_does_not_track_environment_secrets():
    tracked = subprocess.run(
        ["git", "ls-files"],
        capture_output=True,
        check=True,
        text=True,
    ).stdout.splitlines()
    secret_files = [
        path
        for path in tracked
        if Path(path).name in {".env", ".env.local"}
    ]
    assert secret_files == []
