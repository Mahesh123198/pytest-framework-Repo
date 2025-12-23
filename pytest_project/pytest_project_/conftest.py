import pytest
import sys
import os
from src.accumator import Accumator


PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, PROJECT_ROOT)

@pytest.fixture
def accum():
    yield Accumator()
    print("Done setup the succesfully.....")

@pytest.fixture
def accum2():
    return Accumator()

def pytest_configure(config):
    config.option.htmlpath = "reports/report.html"
    config.option.self_contained_html = True


