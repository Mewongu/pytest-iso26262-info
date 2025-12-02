"""JUnit XML formatting with ISO26262 safety object information."""

import xml.etree.ElementTree as ET
from typing import Any

from .decorators import get_safety_objects, get_test_metadata
from .models import SafetyObject


def add_iso26262_to_testcase(
    testcase_element: ET.Element, test_item_id: str, test_items: dict
) -> None:
    """Add ISO26262 section to a testcase XML element.

    Args:
        testcase_element: The XML testcase element to modify
        test_item_id: The test item identifier
        test_items: Dictionary mapping test IDs to pytest items
    """
    # Get the test item from our stored collection
    test_item = test_items.get(test_item_id)
    if not test_item:
        return

    # Get safety objects and test metadata from the test item
    safety_objects = get_safety_objects(test_item)
    test_metadata = get_test_metadata(test_item)

    if safety_objects and test_metadata:
        # Create iso26262 container element
        iso26262_element = ET.SubElement(testcase_element, "iso26262")

        # Check if this is wrapper-based or legacy approach
        is_wrapper_based = test_metadata.get("is_wrapper_based", False)

        if is_wrapper_based:
            # Handle wrapper-based approach with per-object verification parameters
            wrapper_data = test_metadata.get("wrapper_data", [])
            for data in wrapper_data:
                safety_obj = data["safety_object"]
                test_method = data["test_method"]
                test_level = data["test_level"]
                verification_aspect = data["verification_aspect"]

                safety_xml = format_safety_object_for_xml(
                    safety_obj, test_method, test_level, verification_aspect
                )
                iso26262_element.append(safety_xml)
        else:
            # Handle legacy approach with shared verification parameters
            test_method = test_metadata.get("test_method")
            test_level = test_metadata.get("test_level")
            verification_aspect = test_metadata.get("verification_aspect")

            if test_method and test_level and verification_aspect:
                # Add each safety object with shared test-specific parameters
                for safety_obj in safety_objects:
                    safety_xml = format_safety_object_for_xml(
                        safety_obj, test_method, test_level, verification_aspect
                    )
                    iso26262_element.append(safety_xml)


def format_safety_object_for_xml(
    safety_obj: SafetyObject, test_method: Any, test_level: Any, verification_aspect: Any
) -> ET.Element:
    """Format a safety object as an XML element.

    Args:
        safety_obj: SafetyObject to format
        test_method: Test method for this specific test
        test_level: Test level for this specific test
        verification_aspect: Verification aspect for this specific test

    Returns:
        XML element representing the safety object
    """
    safety_element = ET.Element("safety-object")

    # Get attributes from the safety object with test-specific parameters
    attributes = safety_obj.to_xml_attributes(test_method, test_level, verification_aspect)

    # Set all attributes on the XML element
    for key, value in attributes.items():
        safety_element.set(key, value)

    return safety_element


def get_testcase_id_from_element(testcase_element: ET.Element) -> str:
    """Extract test item ID from a testcase XML element.

    Args:
        testcase_element: The XML testcase element

    Returns:
        Test item identifier string
    """
    classname = testcase_element.get("classname", "")
    name = testcase_element.get("name", "")

    # Combine classname and name - the XML already has the correct format
    if classname:
        return f"{classname}::{name}"
    else:
        return name
