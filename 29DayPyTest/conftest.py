import pytest
from selenium.webdriver.chrome import webdriver
from selenium import webdriver


@pytest.fixture()
def setup(browser):
    if browser=="chrome":
        driver=webdriver.Chrome()
    elif browser=="edge":
        driver=webdriver.Edge()
    elif browser=="firefox":
        driver=webdriver.Firefox()
    return driver

def pytest_addoption(parser):  #This will get value from CLI
    parser.addoption("--browser")

@pytest.fixture()
def browser (request):  #This will return the Browser value to setup method
    return request.config.getoption("--browser")

    ]