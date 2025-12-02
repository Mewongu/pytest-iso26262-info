"""Test ISO26262 models and data structures."""

from pytest_iso26262_info import (
    AsilLevel,
    RequirementLevel,
    SafetyRequirement,
    TestLevel,
    TestMethod,
    VerificationAspect,
    get_valid_methods_for_aspect,
    is_method_valid_for_aspect,
    suggest_aspect_for_method,
)


def test_asil_level_enum():
    """Test AsilLevel enumeration values."""
    assert AsilLevel.QM.value == "qm"
    assert AsilLevel.ASIL_A.value == "asil_a"
    assert AsilLevel.ASIL_B.value == "asil_b"
    assert AsilLevel.ASIL_C.value == "asil_c"
    assert AsilLevel.ASIL_D.value == "asil_d"


def test_requirement_level_enum():
    """Test RequirementLevel enumeration values."""
    assert RequirementLevel.FUNCTIONAL.value == "functional"
    assert RequirementLevel.TECHNICAL.value == "technical"
    assert RequirementLevel.SOFTWARE.value == "software"
    assert RequirementLevel.HARDWARE.value == "hardware"


def test_test_level_enum():
    """Test TestLevel enumeration values."""
    assert TestLevel.UNIT.value == "unit"
    assert TestLevel.INTEGRATION.value == "integration"
    assert TestLevel.EMBEDDED.value == "embedded"
    assert TestLevel.SYSTEM_HW_SW.value == "system_hw_sw"
    assert TestLevel.SYSTEM.value == "system"
    assert TestLevel.VEHICLE.value == "vehicle"


def test_test_method_enum():
    """Test TestMethod enumeration values."""
    assert TestMethod.REQUIREMENTS_BASED_TEST.value == "requirements_based_test"
    assert TestMethod.BOUNDARY_VALUE_ANALYSIS.value == "boundary_value_analysis"
    assert TestMethod.FAULT_INJECTION_TEST.value == "fault_injection_test"


def test_safety_requirement_creation():
    """Test SafetyRequirement dataclass creation."""
    req = SafetyRequirement(
        object_id="REQ-001",
        asil=AsilLevel.ASIL_B,
        description="Test requirement",
        requirement_level=RequirementLevel.FUNCTIONAL,
        safety_goal="Test safety goal",
    )

    assert req.object_id == "REQ-001"
    assert req.asil == AsilLevel.ASIL_B
    assert req.description == "Test requirement"
    assert req.requirement_level == RequirementLevel.FUNCTIONAL
    assert req.safety_goal == "Test safety goal"
    # Test-specific attributes are no longer part of the safety object


def test_safety_requirement_xml_attributes():
    """Test SafetyRequirement XML attributes generation."""
    req = SafetyRequirement(
        object_id="REQ-001",
        asil=AsilLevel.ASIL_B,
        description="Test requirement",
        requirement_level=RequirementLevel.FUNCTIONAL,
        safety_goal="Test safety goal",
    )

    # Test-specific parameters passed to to_xml_attributes
    attrs = req.to_xml_attributes(
        test_method=TestMethod.REQUIREMENTS_BASED_TEST,
        test_level=TestLevel.INTEGRATION,
        verification_aspect=VerificationAspect.SYSTEM_FUNCTIONAL_TECHNICAL_SAFETY,
    )

    expected = {
        "id": "REQ-001",
        "asil": "asil_b",
        "type": "requirement",
        "test-method": "requirements_based_test",
        "test-level": "integration",
        "requirement-level": "functional",
        "verification-aspect": "system_functional_technical_safety",
        "safety-goal": "Test safety goal",
    }

    assert attrs == expected


def test_safety_requirement_with_parent():
    """Test SafetyRequirement with parent requirement."""
    req = SafetyRequirement(
        object_id="REQ-002",
        asil=AsilLevel.ASIL_C,
        description="Child requirement",
        requirement_level=RequirementLevel.SOFTWARE,
        safety_goal="Child safety goal",
        parent_requirement="REQ-001",
    )

    attrs = req.to_xml_attributes(
        test_method=TestMethod.REQUIREMENTS_BASED_TEST,
        test_level=TestLevel.SYSTEM,
        verification_aspect=VerificationAspect.SYSTEM_FUNCTIONAL_TECHNICAL_SAFETY,
    )
    assert attrs["parent-requirement"] == "REQ-001"


# === Validation Function Tests ===


def test_is_method_valid_for_aspect():
    """Test validation of method-aspect combinations."""
    # Valid combinations
    assert (
        is_method_valid_for_aspect(
            TestMethod.REQUIREMENTS_BASED_TEST, VerificationAspect.UNIT_VERIFICATION
        )
        is True
    )

    assert (
        is_method_valid_for_aspect(
            TestMethod.FAULT_INJECTION_TEST, VerificationAspect.EMBEDDED_SOFTWARE_VERIFICATION
        )
        is True
    )

    assert (
        is_method_valid_for_aspect(
            TestMethod.PERFORMANCE_TEST, VerificationAspect.HW_SW_SAFETY_MECHANISM_PERFORMANCE
        )
        is True
    )

    # Invalid combinations
    assert (
        is_method_valid_for_aspect(
            TestMethod.WALK_THROUGH, VerificationAspect.VEHICLE_FUNCTIONAL_SAFETY_REQUIREMENTS
        )
        is False
    )

    assert (
        is_method_valid_for_aspect(TestMethod.LONG_TERM_TEST, VerificationAspect.UNIT_VERIFICATION)
        is False
    )


def test_get_valid_methods_for_aspect():
    """Test getting valid methods for verification aspects."""
    # Unit verification should have many methods
    unit_methods = get_valid_methods_for_aspect(VerificationAspect.UNIT_VERIFICATION)
    assert TestMethod.REQUIREMENTS_BASED_TEST in unit_methods
    assert TestMethod.STATIC_CODE_ANALYSIS in unit_methods
    assert TestMethod.FAULT_INJECTION_TEST in unit_methods
    assert len(unit_methods) == 14  # Per ISO 26262-6 Chapter 9

    # Embedded verification should have only 2 methods
    embedded_methods = get_valid_methods_for_aspect(
        VerificationAspect.EMBEDDED_SOFTWARE_VERIFICATION
    )
    assert embedded_methods == {TestMethod.REQUIREMENTS_BASED_TEST, TestMethod.FAULT_INJECTION_TEST}

    # HW-SW interface consistency should have only 1 method
    consistency_methods = get_valid_methods_for_aspect(
        VerificationAspect.HW_SW_INTERFACE_CONSISTENCY
    )
    assert consistency_methods == {TestMethod.INTERFACE_CONSISTENCY_CHECK}


def test_suggest_aspect_for_method():
    """Test finding aspects that allow specific methods."""
    # Requirements-based test should be valid for many aspects
    req_aspects = suggest_aspect_for_method(TestMethod.REQUIREMENTS_BASED_TEST)
    assert VerificationAspect.UNIT_VERIFICATION in req_aspects
    assert VerificationAspect.SYSTEM_FUNCTIONAL_TECHNICAL_SAFETY in req_aspects
    assert VerificationAspect.VEHICLE_FUNCTIONAL_SAFETY_REQUIREMENTS in req_aspects

    # Walk-through should only be valid for unit verification
    walkthrough_aspects = suggest_aspect_for_method(TestMethod.WALK_THROUGH)
    assert walkthrough_aspects == {VerificationAspect.UNIT_VERIFICATION}

    # Long-term test should only be valid for vehicle aspects
    longterm_aspects = suggest_aspect_for_method(TestMethod.LONG_TERM_TEST)
    vehicle_aspects = {
        VerificationAspect.VEHICLE_FUNCTIONAL_SAFETY_REQUIREMENTS,
        VerificationAspect.VEHICLE_SAFETY_MECHANISM_PERFORMANCE,
        VerificationAspect.VEHICLE_ROBUSTNESS,
    }
    assert longterm_aspects == vehicle_aspects


# === SafetyRequirement Validation Tests ===


# Note: Validation tests moved to decorator level - safety objects no longer validate test methods
