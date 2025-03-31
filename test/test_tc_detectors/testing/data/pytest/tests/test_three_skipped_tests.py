import pytest


@pytest.mark.skip(reason="Feature not implemented yet")
def test_not_implemented():
    assert True


@pytest.mark.skip(reason="Dependent service is down")
def test_external_service():
    assert True


@pytest.mark.skip(reason="Bug reported, waiting for fix")
def test_known_bug():
    assert True
