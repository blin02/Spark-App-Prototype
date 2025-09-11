from pathlib import Path
import pytest

from service.validate_service_gx import ValidateServiceGX

"""
In pytest, any fixtures you define in a conftest.py file are available to all test files in the same directory and any subdirectories.
"""

@pytest.fixture (scope="module")
def resource_dir():
    tests_dir_path = Path(__file__).parent.absolute()
    return  tests_dir_path / "resources"

@pytest.fixture(scope="module")
def validation_service():
    project_dir_path = Path(__file__).parent.parent.absolute()
    gx_context_root_dir = f"{project_dir_path}/src/great_expectations"
    print(gx_context_root_dir)
    return ValidateServiceGX(gx_context_root_dir)