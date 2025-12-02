"""Pytest decorators for ISO26262 safety object annotations."""

from collections.abc import Callable
from typing import Any, Union

import pytest

from .models import (
    SafetyObjectType,
    TestLevel,
    TestMethod,
    VerificationAspect,
    get_valid_methods_for_aspect,
    is_method_valid_for_aspect,
)
from .test_wrappers import TestWrapperType, is_test_wrapper


def iso26262(
    safety_objects: Union[
        list[SafetyObjectType],
        list[TestWrapperType],
        list[Union[SafetyObjectType, TestWrapperType]],
    ],
    test_method: TestMethod | None = None,
    test_level: TestLevel | None = None,
    verification_aspect: VerificationAspect | None = None,
    auto_marks: bool = True,
) -> Callable[[Any], Any]:
    if not isinstance(safety_objects, list):
        raise TypeError("safety_objects must be a list of safety object or test wrapper instances")

    # Detect usage pattern and extract verification parameters
    if _contains_test_wrappers(safety_objects):
        # New wrapper-based approach or mixed approach
        return _handle_wrapper_based_approach(safety_objects, auto_marks)
    else:
        # Legacy explicit parameters approach
        return _handle_legacy_approach(
            safety_objects, test_method, test_level, verification_aspect, auto_marks
        )


def _contains_test_wrappers(objects: list) -> bool:
    """Check if the list contains any test wrapper instances."""
    return any(is_test_wrapper(obj) for obj in objects)


def _handle_wrapper_based_approach(objects: list, auto_marks: bool = True) -> Callable[[Any], Any]:
    """Handle the new wrapper-based approach with per-object verification parameters."""
    from .models import SafetyObject

    # Extract wrapper and raw object information
    wrapper_data = []

    for obj in objects:
        if is_test_wrapper(obj):
            # Extract from test wrapper
            safety_obj = obj.safety_object
            if not isinstance(safety_obj, SafetyObject):
                raise TypeError(
                    f"Wrapper contains invalid safety object: {type(safety_obj).__name__}"
                )

            # Validate method-aspect combination
            if not is_method_valid_for_aspect(obj.test_method, obj.verification_aspect):
                valid_methods = get_valid_methods_for_aspect(obj.verification_aspect)
                valid_methods_str = ", ".join(method.value for method in valid_methods)
                raise ValueError(
                    f"Test method '{obj.test_method.value}' is not valid for verification aspect "
                    f"'{obj.verification_aspect.value}' according to ISO 26262. "
                    f"Valid methods for this aspect are: {valid_methods_str}"
                )

            wrapper_data.append(
                {
                    "safety_object": safety_obj,
                    "test_method": obj.test_method,
                    "test_level": obj.test_level,
                    "verification_aspect": obj.verification_aspect,
                }
            )
        else:
            # Raw safety object - this shouldn't happen in pure wrapper mode
            # but we'll handle it for mixed usage
            raise TypeError(
                "Mixed wrapper and raw safety objects not supported yet. Use all wrappers or all raw objects."
            )

    # Build marker kwargs with per-object verification data
    safety_objects = [data["safety_object"] for data in wrapper_data]
    marker_kwargs = {
        "safety_objects": safety_objects,
        "object_ids": [obj.object_id for obj in safety_objects],
        "asil_levels": [obj.asil for obj in safety_objects],
        "requirement_levels": [getattr(obj, "requirement_level", None) for obj in safety_objects],
        "safety_goals": [obj.safety_goal for obj in safety_objects],
        "object_types": [obj.get_object_type() for obj in safety_objects],
        "highest_asil": _get_highest_asil([obj.asil for obj in safety_objects]),
        # Store per-object verification parameters
        "wrapper_data": wrapper_data,
        "is_wrapper_based": True,
    }

    # Generate automatic marks and combine with iso26262 mark
    automatic_marks = _generate_automatic_marks(
        safety_objects=safety_objects, wrapper_data=wrapper_data, auto_marks=auto_marks
    )

    # Create a function that applies both the iso26262 mark and automatic marks
    def combined_marker(func):
        # Apply the iso26262 mark
        marked_func = pytest.mark.iso26262(**marker_kwargs)(func)

        # Apply all automatic marks
        for mark in automatic_marks:
            marked_func = mark(marked_func)

        return marked_func

    return combined_marker


def _handle_legacy_approach(
    safety_objects: list,
    test_method: TestMethod | None,
    test_level: TestLevel | None,
    verification_aspect: VerificationAspect | None,
    auto_marks: bool = True,
) -> Callable[[Any], Any]:
    """Handle the legacy explicit parameters approach."""
    # Validate required parameters
    if test_method is None or test_level is None or verification_aspect is None:
        raise TypeError(
            "test_method, test_level, and verification_aspect are required when not using test wrappers"
        )

    from .models import SafetyObject

    for obj in safety_objects:
        if not isinstance(obj, SafetyObject):
            raise TypeError(f"Expected SafetyObject subclass, got {type(obj).__name__}")

    # Validate test method and verification aspect combination
    if not is_method_valid_for_aspect(test_method, verification_aspect):
        valid_methods = get_valid_methods_for_aspect(verification_aspect)
        valid_methods_str = ", ".join(method.value for method in valid_methods)
        raise ValueError(
            f"Test method '{test_method.value}' is not valid for verification aspect "
            f"'{verification_aspect.value}' according to ISO 26262. "
            f"Valid methods for this aspect are: {valid_methods_str}"
        )

    # Extract metadata for pytest markers
    marker_kwargs = {
        "safety_objects": safety_objects,
        "object_ids": [obj.object_id for obj in safety_objects],
        "asil_levels": [obj.asil for obj in safety_objects],
        "requirement_levels": [getattr(obj, "requirement_level", None) for obj in safety_objects],
        "test_level": test_level,
        "test_method": test_method,
        "verification_aspect": verification_aspect,
        "safety_goals": [obj.safety_goal for obj in safety_objects],
        "object_types": [obj.get_object_type() for obj in safety_objects],
        "highest_asil": _get_highest_asil([obj.asil for obj in safety_objects]),
        "is_wrapper_based": False,
    }

    # Generate automatic marks and combine with iso26262 mark
    automatic_marks = _generate_automatic_marks(
        safety_objects=safety_objects,
        test_method=test_method,
        test_level=test_level,
        verification_aspect=verification_aspect,
        auto_marks=auto_marks,
    )

    # Create a function that applies both the iso26262 mark and automatic marks
    def combined_marker(func):
        # Apply the iso26262 mark
        marked_func = pytest.mark.iso26262(**marker_kwargs)(func)

        # Apply all automatic marks
        for mark in automatic_marks:
            marked_func = mark(marked_func)

        return marked_func

    return combined_marker


def _get_highest_asil(asil_levels: list) -> str:
    """Determine the highest ASIL level from a list of ASIL levels."""
    from .models import AsilLevel

    asil_priority = {
        AsilLevel.QM: 0,
        AsilLevel.ASIL_A: 1,
        AsilLevel.ASIL_B: 2,
        AsilLevel.ASIL_C: 3,
        AsilLevel.ASIL_D: 4,
    }

    if not asil_levels:
        return AsilLevel.QM.value

    highest = max(asil_levels, key=lambda x: asil_priority[x])
    return str(highest.value)


def _generate_automatic_marks(
    safety_objects: list,
    wrapper_data: list | None = None,
    test_method: TestMethod | None = None,
    test_level: TestLevel | None = None,
    verification_aspect: VerificationAspect | None = None,
    auto_marks: bool = True,
) -> list[pytest.MarkDecorator]:
    """Generate automatic pytest marks based on ISO 26262 metadata.

    Args:
        safety_objects: List of safety objects
        wrapper_data: Wrapper data for per-object verification (if wrapper-based)
        test_method: Test method (if legacy approach)
        test_level: Test level (if legacy approach)
        verification_aspect: Verification aspect (if legacy approach)
        auto_marks: Whether to generate automatic marks

    Returns:
        List of pytest mark decorators to apply
    """
    if not auto_marks:
        return []

    marks = []

    # Collect all unique values across objects
    all_asil_levels = set()
    all_test_methods = set()
    all_verification_aspects = set()
    all_test_levels = set()
    all_object_types = set()
    all_interface_types = set()
    all_requirement_levels = set()

    # Extract data based on approach
    if wrapper_data:
        # Wrapper-based approach - per-object verification parameters
        for data in wrapper_data:
            safety_obj = data["safety_object"]
            all_asil_levels.add(safety_obj.asil)
            all_test_methods.add(data["test_method"])
            all_verification_aspects.add(data["verification_aspect"])
            all_test_levels.add(data["test_level"])
            all_object_types.add(safety_obj.get_object_type())

            # Add interface/requirement specific attributes
            if hasattr(safety_obj, "interface_type"):
                all_interface_types.add(safety_obj.interface_type)
            if hasattr(safety_obj, "requirement_level"):
                all_requirement_levels.add(safety_obj.requirement_level)
    else:
        # Legacy approach - shared verification parameters
        for safety_obj in safety_objects:
            all_asil_levels.add(safety_obj.asil)
            all_object_types.add(safety_obj.get_object_type())

            if hasattr(safety_obj, "interface_type"):
                all_interface_types.add(safety_obj.interface_type)
            if hasattr(safety_obj, "requirement_level"):
                all_requirement_levels.add(safety_obj.requirement_level)

        # Add shared parameters
        if test_method:
            all_test_methods.add(test_method)
        if verification_aspect:
            all_verification_aspects.add(verification_aspect)
        if test_level:
            all_test_levels.add(test_level)

    # Generate ASIL level marks
    for asil in all_asil_levels:
        # Extract just the level part (e.g., "asil_d" -> "d", "qm" -> "qm")
        asil_name = asil.value.lower().replace("asil_", "")
        marks.append(pytest.mark.__getattr__(f"asil_{asil_name}"))

    # Generate test method marks
    for method in all_test_methods:
        marks.append(pytest.mark.__getattr__(method.value))

    # Generate verification aspect marks
    for aspect in all_verification_aspects:
        marks.append(pytest.mark.__getattr__(aspect.value))

    # Generate test level marks
    for level in all_test_levels:
        marks.append(pytest.mark.__getattr__(f"{level.value}_level"))

    # Generate object type marks
    for obj_type in all_object_types:
        marks.append(pytest.mark.__getattr__(f"{obj_type}_tests"))

    # Generate interface type marks
    for interface_type in all_interface_types:
        marks.append(pytest.mark.__getattr__(interface_type.value))

    # Generate requirement level marks
    for req_level in all_requirement_levels:
        marks.append(pytest.mark.__getattr__(f"{req_level.value}_requirement"))

    return marks


def get_safety_objects(item: Any) -> list[SafetyObjectType]:
    """Extract safety objects from a pytest test item."""
    iso_marker = item.get_closest_marker("iso26262")
    if not iso_marker:
        return []

    safety_objects = iso_marker.kwargs.get("safety_objects", [])
    return list(safety_objects)


def get_test_metadata(item: Any) -> dict[str, Any]:
    """Extract ISO 26262 metadata from a pytest test item."""
    iso_marker = item.get_closest_marker("iso26262")
    if not iso_marker:
        return {}

    return dict(iso_marker.kwargs)
