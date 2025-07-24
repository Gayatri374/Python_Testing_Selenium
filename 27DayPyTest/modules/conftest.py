import pytest


@pytest.fixture()


def setup():
    print('Launching Browser')  # Executes once before every test method
    yield
    print('Closing Browser')  # Executes once after every test method
