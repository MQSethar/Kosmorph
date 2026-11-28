import pytest


@pytest.fixture(autouse=True)
def isolated_app_home(tmp_path, monkeypatch):
    """Redirect all Kosmorph state and config directories to a temp folder."""
    monkeypatch.setenv("KOSMORPH_HOME", str(tmp_path / ".kosmorph"))
