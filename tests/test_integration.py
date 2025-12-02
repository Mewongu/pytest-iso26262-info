"""Integration tests for the complete plugin functionality."""

import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from pytest_iso26262_info import (
    AsilLevel,
    RequirementLevel,
    SafetyRequirement,
    TestLevel,
    TestMethod,
    VerificationAspect,
    iso26262,
)


def test_plugin_generates_xml_output(pytestconfig):
    """Test that the plugin generates correct XML output."""
    # Create a temporary test file
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)
        test_file = temp_path / "test_example.py"
        xml_file = temp_path / "junit.xml"

        # Write a test file with ISO26262 decorators
        test_content = '''
from pytest_iso26262_info import (
    AsilLevel,
    RequirementLevel,
    SafetyRequirement,
    TestLevel,
    TestMethod,
    VerificationAspect,
    iso26262,
)

req = SafetyRequirement(
    object_id="REQ-TEST-001",
    asil=AsilLevel.ASIL_B,
    description="Test requirement for integration test",
    requirement_level=RequirementLevel.FUNCTIONAL,
    safety_goal="Demonstrate XML output generation"
)

@iso26262(
    safety_objects=[req],
    test_method=TestMethod.REQUIREMENTS_BASED_TEST,
    test_level=TestLevel.SYSTEM,
    verification_aspect=VerificationAspect.SYSTEM_FUNCTIONAL_TECHNICAL_SAFETY
)
def test_example_with_iso26262():
    """Example test with ISO26262 annotation."""
    assert True

def test_example_without_iso26262():
    """Example test without ISO26262 annotation."""
    assert True
'''

        test_file.write_text(test_content)

        # Run pytest with JUnit XML output
        result = pytest.main([str(test_file), f"--junitxml={xml_file}", "-v"])

        # Check that tests passed
        assert result == 0

        # Parse the generated XML
        assert xml_file.exists(), "JUnit XML file should have been created"

        tree = ET.parse(xml_file)
        root = tree.getroot()

        # Find testcase elements
        testcases = root.findall(".//testcase")
        assert len(testcases) == 2, "Should have 2 test cases"

        # Find the test with ISO26262 annotation
        annotated_test = None
        non_annotated_test = None

        for testcase in testcases:
            if "test_example_with_iso26262" in testcase.get("name", ""):
                annotated_test = testcase
            elif "test_example_without_iso26262" in testcase.get("name", ""):
                non_annotated_test = testcase

        assert annotated_test is not None, "Should find annotated test"
        assert non_annotated_test is not None, "Should find non-annotated test"

        # Check that annotated test has ISO26262 information
        iso26262_element = annotated_test.find("iso26262")
        assert iso26262_element is not None, "Annotated test should have iso26262 element"

        safety_objects = iso26262_element.findall("safety-object")
        assert len(safety_objects) == 1, "Should have one safety object"

        safety_obj = safety_objects[0]
        assert safety_obj.get("id") == "REQ-TEST-001"
        assert safety_obj.get("asil") == "asil_b"
        assert safety_obj.get("type") == "requirement"
        assert safety_obj.get("test-method") == "requirements_based_test"
        assert safety_obj.get("test-level") == "system"
        assert safety_obj.get("requirement-level") == "functional"
        assert safety_obj.get("safety-goal") == "Demonstrate XML output generation"

        # Check that non-annotated test does NOT have ISO26262 information
        non_annotated_iso = non_annotated_test.find("iso26262")
        assert non_annotated_iso is None, "Non-annotated test should not have iso26262 element"


def test_multiple_safety_objects():
    """Test that multiple safety objects are correctly handled."""
    req1 = SafetyRequirement(
        object_id="REQ-001",
        asil=AsilLevel.ASIL_B,
        description="First requirement",
        requirement_level=RequirementLevel.FUNCTIONAL,
        safety_goal="First goal",
    )

    req2 = SafetyRequirement(
        object_id="REQ-002",
        asil=AsilLevel.ASIL_C,
        description="Second requirement",
        requirement_level=RequirementLevel.SOFTWARE,
        safety_goal="Second goal",
    )

    @iso26262(
        safety_objects=[req1, req2],
        test_method=TestMethod.INTERFACE_TEST,
        test_level=TestLevel.INTEGRATION,
        verification_aspect=VerificationAspect.INTEGRATION_VERIFICATION,
    )
    def test_multiple_requirements():
        assert True

    # This test validates the decorator works with multiple objects
    # The actual XML generation is tested in the integration test above
