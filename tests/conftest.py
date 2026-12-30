import os

import pytest


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    """Keep the developer's commit policy out of the test repositories."""
    for name in list(os.environ):
        if name.startswith("CCHK_"):
            monkeypatch.delenv(name)
