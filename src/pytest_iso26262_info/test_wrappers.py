"""Test wrapper classes for ISO26262 verification approaches.

This module provides NamedTuple-based wrapper classes that combine safety objects
with their appropriate verification methods and aspects. Each wrapper class
represents a specific verification approach with smart defaults.

The test level is automatically derived from the safety object's attributes:
- RequirementLevel.FUNCTIONAL → TestLevel.SYSTEM
- RequirementLevel.TECHNICAL → TestLevel.SYSTEM_HW_SW
- RequirementLevel.SOFTWARE → TestLevel.INTEGRATION
- InterfaceType.EXTERNAL → TestLevel.SYSTEM
- InterfaceType.INTERNAL → TestLevel.SYSTEM_HW_SW
"""

from typing import NamedTuple

from .models import (
    Interface,
    InterfaceType,
    RequirementLevel,
    SafetyObject,
    SafetyRequirement,
    TestLevel,
    TestMethod,
    VerificationAspect,
)


def _derive_test_level(safety_object: SafetyObject) -> TestLevel:
    """Derive the appropriate test level from a safety object's attributes.

    Args:
        safety_object: The safety object to analyze

    Returns:
        The appropriate test level for this safety object
    """
    if isinstance(safety_object, SafetyRequirement):
        level_mapping = {
            RequirementLevel.FUNCTIONAL: TestLevel.SYSTEM,
            RequirementLevel.TECHNICAL: TestLevel.SYSTEM_HW_SW,
            RequirementLevel.SOFTWARE: TestLevel.INTEGRATION,
            RequirementLevel.HARDWARE: TestLevel.SYSTEM_HW_SW,
        }
        return level_mapping.get(safety_object.requirement_level, TestLevel.SYSTEM)

    elif isinstance(safety_object, Interface):
        interface_mapping = {
            InterfaceType.EXTERNAL: TestLevel.SYSTEM,
            InterfaceType.INTERNAL: TestLevel.SYSTEM_HW_SW,
        }
        return interface_mapping.get(safety_object.interface_type, TestLevel.SYSTEM)

    else:
        # Default for SafetyMechanism and unknown types
        return TestLevel.SYSTEM


# ======================== REQUIREMENTS TESTING ========================


class FunctionalRequirementsTest(NamedTuple):
    """Test wrapper for functional safety requirements verification.

    Uses requirements-based testing to verify that functional safety requirements
    are correctly implemented in the system.

    Example:
        FunctionalRequirementsTest(functional_requirement)
    """

    safety_object: SafetyObject
    test_method: TestMethod = TestMethod.REQUIREMENTS_BASED_TEST
    verification_aspect: VerificationAspect = VerificationAspect.SYSTEM_FUNCTIONAL_TECHNICAL_SAFETY

    @property
    def test_level(self) -> TestLevel:
        """Derive test level from safety object."""
        return _derive_test_level(self.safety_object)


class TechnicalSafetyTest(NamedTuple):
    """Test wrapper for technical safety requirements verification.

    Uses requirements-based testing to verify technical safety requirements
    at the hardware-software integration level.

    Example:
        TechnicalSafetyTest(technical_requirement)
    """

    safety_object: SafetyObject
    test_method: TestMethod = TestMethod.REQUIREMENTS_BASED_TEST
    verification_aspect: VerificationAspect = VerificationAspect.HW_SW_TECHNICAL_SAFETY_REQUIREMENTS

    @property
    def test_level(self) -> TestLevel:
        """Derive test level from safety object."""
        return _derive_test_level(self.safety_object)


class IntegrationVerificationTest(NamedTuple):
    """Test wrapper for integration-level verification.

    Uses requirements-based testing at the integration level to verify
    software integration and interfaces.

    Example:
        IntegrationVerificationTest(software_requirement)
    """

    safety_object: SafetyObject
    test_method: TestMethod = TestMethod.REQUIREMENTS_BASED_TEST
    verification_aspect: VerificationAspect = VerificationAspect.INTEGRATION_VERIFICATION

    @property
    def test_level(self) -> TestLevel:
        """Derive test level from safety object."""
        return _derive_test_level(self.safety_object)


# ======================== INTERFACE TESTING ========================


class ExternalInterfaceTest(NamedTuple):
    """Test wrapper for external interface verification.

    Uses external interface testing to verify interfaces that connect
    the system to external components.

    Example:
        ExternalInterfaceTest(can_interface)
    """

    safety_object: SafetyObject
    test_method: TestMethod = TestMethod.EXTERNAL_INTERFACE_TEST
    verification_aspect: VerificationAspect = VerificationAspect.SYSTEM_EXTERNAL_INTERFACES

    @property
    def test_level(self) -> TestLevel:
        """Derive test level from safety object."""
        return _derive_test_level(self.safety_object)


class InternalInterfaceTest(NamedTuple):
    """Test wrapper for internal interface verification.

    Uses internal interface testing to verify interfaces between
    internal system components.

    Example:
        InternalInterfaceTest(spi_interface)
    """

    safety_object: SafetyObject
    test_method: TestMethod = TestMethod.INTERNAL_INTERFACE_TEST
    verification_aspect: VerificationAspect = VerificationAspect.SYSTEM_INTERNAL_INTERFACES

    @property
    def test_level(self) -> TestLevel:
        """Derive test level from safety object."""
        return _derive_test_level(self.safety_object)


# ======================== PERFORMANCE TESTING ========================


class SafetyMechanismPerformanceTest(NamedTuple):
    """Test wrapper for safety mechanism performance verification.

    Uses performance testing to verify that safety mechanisms meet
    their specified performance criteria.

    Example:
        SafetyMechanismPerformanceTest(emergency_brake_mechanism)
    """

    safety_object: SafetyObject
    test_method: TestMethod = TestMethod.PERFORMANCE_TEST
    verification_aspect: VerificationAspect = VerificationAspect.SYSTEM_SAFETY_MECHANISM_PERFORMANCE

    @property
    def test_level(self) -> TestLevel:
        """Derive test level from safety object."""
        return _derive_test_level(self.safety_object)


class PerformanceTest(NamedTuple):
    """Test wrapper for general performance verification.

    Uses performance testing to verify performance requirements
    across different safety object types.

    Example:
        PerformanceTest(performance_requirement)
    """

    safety_object: SafetyObject
    test_method: TestMethod = TestMethod.PERFORMANCE_TEST
    verification_aspect: VerificationAspect = VerificationAspect.SYSTEM_FUNCTIONAL_TECHNICAL_SAFETY

    @property
    def test_level(self) -> TestLevel:
        """Derive test level from safety object."""
        return _derive_test_level(self.safety_object)


# ======================== FAULT TESTING ========================


class FaultInjectionTest(NamedTuple):
    """Test wrapper for fault injection verification.

    Uses fault injection testing to verify system behavior under
    fault conditions and failure modes.

    Example:
        FaultInjectionTest(safety_requirement)
    """

    safety_object: SafetyObject
    test_method: TestMethod = TestMethod.FAULT_INJECTION_TEST
    verification_aspect: VerificationAspect = VerificationAspect.SYSTEM_FUNCTIONAL_TECHNICAL_SAFETY

    @property
    def test_level(self) -> TestLevel:
        """Derive test level from safety object."""
        return _derive_test_level(self.safety_object)


# ======================== ROBUSTNESS TESTING ========================


class RobustnessStressTest(NamedTuple):
    """Test wrapper for robustness verification using stress testing.

    Uses stress testing to verify system robustness under adverse
    conditions and environmental stress.

    Example:
        RobustnessStressTest(robustness_requirement)
    """

    safety_object: SafetyObject
    test_method: TestMethod = TestMethod.STRESS_TEST
    verification_aspect: VerificationAspect = VerificationAspect.SYSTEM_ROBUSTNESS

    @property
    def test_level(self) -> TestLevel:
        """Derive test level from safety object."""
        return _derive_test_level(self.safety_object)


class RobustnessEnvironmentalTest(NamedTuple):
    """Test wrapper for environmental robustness verification.

    Uses environmental interference testing to verify system robustness
    under various environmental conditions.

    Example:
        RobustnessEnvironmentalTest(environmental_requirement)
    """

    safety_object: SafetyObject
    test_method: TestMethod = TestMethod.ENVIRONMENTAL_INTERFERENCE_TEST
    verification_aspect: VerificationAspect = VerificationAspect.SYSTEM_ROBUSTNESS

    @property
    def test_level(self) -> TestLevel:
        """Derive test level from safety object."""
        return _derive_test_level(self.safety_object)


# ======================== TYPE ALIASES ========================

# Union type for all test wrapper classes
TestWrapperType = (
    FunctionalRequirementsTest
    | TechnicalSafetyTest
    | IntegrationVerificationTest
    | ExternalInterfaceTest
    | InternalInterfaceTest
    | SafetyMechanismPerformanceTest
    | PerformanceTest
    | FaultInjectionTest
    | RobustnessStressTest
    | RobustnessEnvironmentalTest
)


def is_test_wrapper(obj: object) -> bool:
    """Check if an object is a test wrapper class instance.

    Args:
        obj: Object to check

    Returns:
        True if obj is a test wrapper class instance
    """
    return isinstance(
        obj,
        (
            FunctionalRequirementsTest,
            TechnicalSafetyTest,
            IntegrationVerificationTest,
            ExternalInterfaceTest,
            InternalInterfaceTest,
            SafetyMechanismPerformanceTest,
            PerformanceTest,
            FaultInjectionTest,
            RobustnessStressTest,
            RobustnessEnvironmentalTest,
        ),
    )
