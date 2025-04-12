"""Test Simba."""

import simba


def test_import() -> None:
    """Test that the app can be imported."""
    assert isinstance(simba.__name__, str)
