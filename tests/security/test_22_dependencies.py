from pathlib import Path


def test_dependencies_use_supported_pinned_versions():
    requirements = Path("requirements.txt").read_text()
    assert "fastapi==0.110.0" not in requirements
    assert "uvicorn==0.27.0" not in requirements
