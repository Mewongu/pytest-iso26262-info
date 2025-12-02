"""Test ISO26262 decorators and metadata extraction."""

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
from pytest_iso26262_info.decorators import get_safety_objects, get_test_metadata


def test_iso26262_decorator_basic():
    """Test basic @iso26262 decorator functionality."""
    req = SafetyRequirement(
        object_id="REQ-001",
        asil=AsilLevel.ASIL_B,
        description="Test requirement",
        requirement_level=RequirementLevel.FUNCTIONAL,
        safety_goal="Test goal",
    )

    # Apply decorator
    decorator = iso26262(
        safety_objects=[req],
        test_method=TestMethod.REQUIREMENTS_BASED_TEST,
        test_level=TestLevel.SYSTEM,
        verification_aspect=VerificationAspect.SYSTEM_FUNCTIONAL_TECHNICAL_SAFETY,
    )

    # Check that it returns a callable decorator function
    assert callable(decorator)

    # Apply the decorator to a dummy function and check it has the mark
    @decorator
    def dummy_test():
        pass

    iso_marker = dummy_test.pytestmark[0]  # First mark should be iso26262
    assert iso_marker.name == "iso26262"


def test_iso26262_decorator_validation():
    """Test input validation for @iso26262 decorator."""
    req = SafetyRequirement(
        object_id="REQ-001",
        asil=AsilLevel.ASIL_B,
        description="Test requirement",
        requirement_level=RequirementLevel.FUNCTIONAL,
        safety_goal="Test goal",
    )

    # Should work with list
    iso26262(
        safety_objects=[req],
        test_method=TestMethod.REQUIREMENTS_BASED_TEST,
        test_level=TestLevel.SYSTEM,
        verification_aspect=VerificationAspect.SYSTEM_FUNCTIONAL_TECHNICAL_SAFETY,
    )

    # Should fail with non-list
    with pytest.raises(TypeError, match="safety_objects must be a list"):
        iso26262(
            safety_objects=req,  # Pass object instead of list
            test_method=TestMethod.REQUIREMENTS_BASED_TEST,
            test_level=TestLevel.SYSTEM,
            verification_aspect=VerificationAspect.SYSTEM_FUNCTIONAL_TECHNICAL_SAFETY,
        )

    # Should fail with non-SafetyObject in list
    with pytest.raises(TypeError, match="Expected SafetyObject subclass"):
        iso26262(
            safety_objects=[req, "invalid"],
            test_method=TestMethod.REQUIREMENTS_BASED_TEST,
            test_level=TestLevel.SYSTEM,
            verification_aspect=VerificationAspect.SYSTEM_FUNCTIONAL_TECHNICAL_SAFETY,
        )


def test_iso26262_multiple_requirements():
    """Test @iso26262 decorator with multiple requirements."""
    req1 = SafetyRequirement(
        object_id="REQ-001",
        asil=AsilLevel.ASIL_B,
        description="First requirement",
        requirement_level=RequirementLevel.FUNCTIONAL,
        safety_goal="Goal 1",
    )

    req2 = SafetyRequirement(
        object_id="REQ-002",
        asil=AsilLevel.ASIL_D,
        description="Second requirement",
        requirement_level=RequirementLevel.SOFTWARE,
        safety_goal="Goal 2",
    )

    decorator = iso26262(
        safety_objects=[req1, req2],
        test_method=TestMethod.REQUIREMENTS_BASED_TEST,
        test_level=TestLevel.SYSTEM,
        verification_aspect=VerificationAspect.SYSTEM_FUNCTIONAL_TECHNICAL_SAFETY,
    )

    # Apply decorator to a test function to get the mark
    @decorator
    def dummy_test():
        pass

    # Check marker kwargs
    iso_marker = dummy_test.pytestmark[0]  # First mark should be iso26262
    kwargs = iso_marker.kwargs
    assert len(kwargs["safety_objects"]) == 2
    assert kwargs["object_ids"] == ["REQ-001", "REQ-002"]
    assert kwargs["asil_levels"] == [AsilLevel.ASIL_B, AsilLevel.ASIL_D]
    assert kwargs["highest_asil"] == "asil_d"  # ASIL_D is highest
    assert kwargs["test_method"] == TestMethod.REQUIREMENTS_BASED_TEST
    assert kwargs["test_level"] == TestLevel.SYSTEM
    assert kwargs["verification_aspect"] == VerificationAspect.SYSTEM_FUNCTIONAL_TECHNICAL_SAFETY


def test_highest_asil_calculation():
    """Test ASIL priority calculation."""
    from pytest_iso26262_info.decorators import _get_highest_asil

    # Test with mixed ASIL levels
    levels = [AsilLevel.ASIL_A, AsilLevel.ASIL_D, AsilLevel.ASIL_B]
    assert _get_highest_asil(levels) == "asil_d"

    # Test with QM
    levels = [AsilLevel.QM, AsilLevel.ASIL_A]
    assert _get_highest_asil(levels) == "asil_a"

    # Test empty list
    assert _get_highest_asil([]) == "qm"


class MockTestItem:
    """Mock pytest test item for testing."""

    def __init__(self, marker_kwargs=None):
        self.marker_kwargs = marker_kwargs or {}

    def get_closest_marker(self, name):
        if name == "iso26262" and self.marker_kwargs:
            return MockMarker(self.marker_kwargs)
        return None


class MockMarker:
    """Mock pytest marker for testing."""

    def __init__(self, kwargs):
        self.kwargs = kwargs


def test_get_safety_objects():
    """Test extracting safety objects from test items."""
    req = SafetyRequirement(
        object_id="REQ-001",
        asil=AsilLevel.ASIL_B,
        description="Test requirement",
        requirement_level=RequirementLevel.FUNCTIONAL,
        safety_goal="Test goal",
    )

    # Test item with marker
    item = MockTestItem({"safety_objects": [req]})
    objects = get_safety_objects(item)
    assert len(objects) == 1
    assert objects[0] == req

    # Test item without marker
    item_no_marker = MockTestItem()
    objects = get_safety_objects(item_no_marker)
    assert objects == []


def test_get_test_metadata():
    """Test extracting metadata from test items."""
    metadata = {"object_ids": ["REQ-001"], "asil_levels": ["asil_b"]}

    # Test item with marker
    item = MockTestItem(metadata)
    result = get_test_metadata(item)
    assert result == metadata

    # Test item without marker
    item_no_marker = MockTestItem()
    result = get_test_metadata(item_no_marker)
    assert result == {}


def test_iso26262_decorator_validation_error():
    """Test that decorator validates test method and aspect combination."""
    req = SafetyRequirement(
        object_id="REQ-001",
        asil=AsilLevel.ASIL_B,
        description="Test requirement",
        requirement_level=RequirementLevel.FUNCTIONAL,
        safety_goal="Test goal",
    )

    # Should fail with invalid method-aspect combination
    with pytest.raises(ValueError, match="Test method 'walk_through' is not valid"):
        iso26262(
            safety_objects=[req],
            test_method=TestMethod.WALK_THROUGH,  # Not valid for vehicle level
            test_level=TestLevel.VEHICLE,
            verification_aspect=VerificationAspect.VEHICLE_FUNCTIONAL_SAFETY_REQUIREMENTS,
        )
