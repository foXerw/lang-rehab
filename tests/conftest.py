from pathlib import Path

import pytest


@pytest.fixture
def fixtures_repo() -> Path:
    return Path(__file__).parent / "fixtures" / "repo"
