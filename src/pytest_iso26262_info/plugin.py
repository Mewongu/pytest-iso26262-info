"""
Core pytest-iso26262-info plugin implementation.

This plugin captures ISO26262 safety object information from test decorators
and embeds it into JUnit XML reports for traceability and compliance.
"""


from typing import Any

import defusedxml.ElementTree as DET  # type: ignore

from .xml_formatter import add_iso26262_to_testcase, get_testcase_id_from_element


def pytest_configure(config):
    """Configure the plugin and register custom marks."""
    config.addinivalue_line(
        "markers", "iso26262: mark test functions with ISO26262 safety object information"
    )

    # Register automatic ISO 26262 marks to avoid warnings

    # ASIL Level marks
    config.addinivalue_line("markers", "asil_qm: QM (Quality Management) level tests")
    config.addinivalue_line("markers", "asil_a: ASIL A level tests")
    config.addinivalue_line("markers", "asil_b: ASIL B level tests")
    config.addinivalue_line("markers", "asil_c: ASIL C level tests")
    config.addinivalue_line("markers", "asil_d: ASIL D level tests")

    # Test Method marks
    config.addinivalue_line("markers", "requirements_based_test: Requirements-based testing method")
    config.addinivalue_line("markers", "performance_test: Performance testing method")
    config.addinivalue_line("markers", "fault_injection_test: Fault injection testing method")
    config.addinivalue_line("markers", "interface_test: Interface testing method")
    config.addinivalue_line("markers", "external_interface_test: External interface testing method")
    config.addinivalue_line("markers", "internal_interface_test: Internal interface testing method")
    config.addinivalue_line("markers", "stress_test: Stress testing method")
    config.addinivalue_line(
        "markers", "environmental_interference_test: Environmental interference testing method"
    )

    # Verification Aspect marks
    config.addinivalue_line(
        "markers",
        "system_functional_technical_safety: System functional and technical safety verification",
    )
    config.addinivalue_line(
        "markers", "system_external_interfaces: System external interfaces verification"
    )
    config.addinivalue_line(
        "markers", "system_internal_interfaces: System internal interfaces verification"
    )
    config.addinivalue_line(
        "markers",
        "system_safety_mechanism_performance: System safety mechanism performance verification",
    )
    config.addinivalue_line("markers", "system_robustness: System robustness verification")
    config.addinivalue_line(
        "markers",
        "hw_sw_technical_safety_requirements: Hardware-software technical safety requirements verification",
    )
    config.addinivalue_line("markers", "integration_verification: Integration verification")

    # Test Level marks
    config.addinivalue_line("markers", "system_level: System level testing")
    config.addinivalue_line(
        "markers", "system_hw_sw_level: System hardware-software integration level testing"
    )
    config.addinivalue_line("markers", "integration_level: Integration level testing")

    # Object Type marks
    config.addinivalue_line("markers", "requirement_tests: Tests verifying safety requirements")
    config.addinivalue_line("markers", "interface_tests: Tests verifying interfaces")
    config.addinivalue_line("markers", "safety_mechanism_tests: Tests verifying safety mechanisms")

    # Interface Type marks
    config.addinivalue_line("markers", "external: External interface tests")
    config.addinivalue_line("markers", "internal: Internal interface tests")

    # Requirement Level marks
    config.addinivalue_line("markers", "functional_requirement: Functional requirement tests")
    config.addinivalue_line("markers", "technical_requirement: Technical requirement tests")
    config.addinivalue_line("markers", "software_requirement: Software requirement tests")
    config.addinivalue_line("markers", "hardware_requirement: Hardware requirement tests")


# Global storage for test items to access during XML modification
_test_items: dict[str, object] = {}


def pytest_runtest_setup(item):
    """Called before each test item is executed.

    Store test items for later XML processing.
    """
    try:
        # Create a test item ID that matches what will be in the XML
        test_id = _get_test_item_id(item)
        _test_items[test_id] = item
    except Exception:
        # Don't let plugin errors break test execution
        pass


def pytest_sessionfinish(session, exitstatus):
    """Called after whole test run finished.

    Modify JUnit XML if it was generated to include ISO26262 information.
    """
    # Modify JUnit XML if it was generated
    if hasattr(session.config, "option") and hasattr(session.config.option, "xmlpath"):
        xmlpath = session.config.option.xmlpath
        if xmlpath:
            modify_junit_xml(xmlpath)

    # Clean up stored test items
    _test_items.clear()


def modify_junit_xml(xml_path: str) -> None:
    """Modify the generated JUnit XML to include ISO26262 safety object information.

    Args:
        xml_path: Path to the JUnit XML file to modify
    """
    try:
        # Parse the existing XML
        tree = DET.parse(xml_path)
        root = tree.getroot()

        # Find all testcase elements and add ISO26262 information
        for testcase in root.iter("testcase"):
            test_id = get_testcase_id_from_element(testcase)
            add_iso26262_to_testcase(testcase, test_id, _test_items)

        # Pretty format the XML
        _indent_xml(root)

        # Write back the modified XML
        tree.write(xml_path, encoding="utf-8", xml_declaration=True)

    except Exception as e:
        # Don't let XML modification errors break the test run
        print(f"Warning: Failed to modify JUnit XML with ISO26262 information: {e}")


def _get_test_item_id(item: Any) -> str:
    """Generate test item ID that matches JUnit XML format.

    Args:
        item: pytest test item

    Returns:
        Test item identifier string
    """
    # Use the nodeid which matches the XML format more closely
    nodeid = item.nodeid

    # Convert file path to module path (replace / with .)
    # and convert .py to module format
    if "::" in nodeid:
        file_part, test_part = nodeid.split("::", 1)
        # Convert file path to module format
        module_path = file_part.replace("/", ".").replace("\\", ".")
        if module_path.endswith(".py"):
            module_path = module_path[:-3]
        return f"{module_path}::{test_part}"
    else:
        # Fallback for simple cases
        return str(nodeid)


def _indent_xml(elem: Any, level: int = 0) -> None:
    """Add pretty-printing indentation to XML elements.

    Args:
        elem: XML element to indent
        level: Current indentation level
    """
    i = "\n" + level * "    "
    if len(elem):
        if not elem.text or not elem.text.strip():
            elem.text = i + "    "
        if not elem.tail or not elem.tail.strip():
            elem.tail = i
        for child in elem:
            _indent_xml(child, level + 1)
        if not elem.tail or not elem.tail.strip():
            elem.tail = i
    else:
        if level and (not elem.tail or not elem.tail.strip()):
            elem.tail = i
