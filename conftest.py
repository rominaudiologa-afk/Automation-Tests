import pytest
import os

def pytest_configure(config):
    if not os.path.exists('reports'):
        os.makedirs('reports')