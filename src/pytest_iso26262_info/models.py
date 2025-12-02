"""ISO26262 safety object models and data structures."""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum
from typing import Union


class AsilLevel(str, Enum):
    """ASIL (Automotive Safety Integrity Level) enumeration."""

    QM = "qm"
    ASIL_A = "asil_a"
    ASIL_B = "asil_b"
    ASIL_C = "asil_c"
    ASIL_D = "asil_d"


class RequirementLevel(str, Enum):
    """Requirement hierarchy level enumeration."""

    FUNCTIONAL = "functional"
    TECHNICAL = "technical"
    SOFTWARE = "software"
    HARDWARE = "hardware"


class VerificationAspect(str, Enum):
    """Verification aspects as defined in ISO26262."""

    __test__ = False  # Tell pytest this is not a test class

    # Software verification aspects (ISO-26262-6)
    UNIT_VERIFICATION = "unit_verification"
    INTEGRATION_VERIFICATION = "integration_verification"
    EMBEDDED_SOFTWARE_VERIFICATION = "embedded_software_verification"

    # HW-SW Level aspects (ISO-26262-4 Chapter 7.4.2)
    HW_SW_TECHNICAL_SAFETY_REQUIREMENTS = "hw_sw_technical_safety_requirements"
    HW_SW_SAFETY_MECHANISM_PERFORMANCE = "hw_sw_safety_mechanism_performance"
    HW_SW_EXTERNAL_INTERFACES = "hw_sw_external_interfaces"
    HW_SW_INTERNAL_INTERFACES = "hw_sw_internal_interfaces"
    HW_SW_INTERFACE_CONSISTENCY = "hw_sw_interface_consistency"
    HW_SW_SAFETY_MECHANISM_EFFECTIVENESS = "hw_sw_safety_mechanism_effectiveness"
    HW_SW_ROBUSTNESS = "hw_sw_robustness"

    # System Level aspects (ISO-26262-4 Chapter 7.4.2)
    SYSTEM_FUNCTIONAL_TECHNICAL_SAFETY = "system_functional_technical_safety"
    SYSTEM_SAFETY_MECHANISM_PERFORMANCE = "system_safety_mechanism_performance"
    SYSTEM_EXTERNAL_INTERFACES = "system_external_interfaces"
    SYSTEM_INTERNAL_INTERFACES = "system_internal_interfaces"
    SYSTEM_INTERFACE_CONSISTENCY = "system_interface_consistency"
    SYSTEM_INTERACTION_COMMUNICATION = "system_interaction_communication"
    SYSTEM_ROBUSTNESS = "system_robustness"

    # Vehicle Level aspects (ISO-26262-4 Chapter 7.4.3)
    VEHICLE_FUNCTIONAL_SAFETY_REQUIREMENTS = "vehicle_functional_safety_requirements"
    VEHICLE_SAFETY_MECHANISM_PERFORMANCE = "vehicle_safety_mechanism_performance"
    VEHICLE_INTERNAL_INTERFACES = "vehicle_internal_interfaces"
    VEHICLE_EXTERNAL_INTERFACES = "vehicle_external_interfaces"
    VEHICLE_INTERACTION_COMMUNICATION = "vehicle_interaction_communication"
    VEHICLE_ROBUSTNESS = "vehicle_robustness"


class TestLevel(str, Enum):
    """Test level enumeration based on ISO26262."""

    __test__ = False  # Tell pytest this is not a test class

    # Software testing levels (ISO-26262-6)
    UNIT = "unit"  # Chapter 9: Software unit verification
    INTEGRATION = "integration"  # Chapter 10: Software integration and verification
    EMBEDDED = "embedded"  # Chapter 11: Testing of embedded software

    # System testing levels (ISO-26262-4)
    SYSTEM_HW_SW = "system_hw_sw"  # Chapter 7.4.2: Hardware-software integration
    SYSTEM = "system"  # Chapter 7.4.2: System integration
    VEHICLE = "vehicle"  # Chapter 7.4.3: Vehicle integration


class TestMethod(str, Enum):
    """Test method enumeration based on ISO26262 verification methods."""

    __test__ = False  # Tell pytest this is not a test class

    # === Unit Level Methods (ISO-26262-6 Chapter 9) ===
    WALK_THROUGH = "walk_through"
    PAIR_PROGRAMMING = "pair_programming"
    INSPECTION = "inspection"
    SEMI_FORMAL_VERIFICATION = "semi_formal_verification"
    FORMAL_VERIFICATION = "formal_verification"
    CONTROL_FLOW_ANALYSIS = "control_flow_analysis"
    DATA_FLOW_ANALYSIS = "data_flow_analysis"
    STATIC_CODE_ANALYSIS = "static_code_analysis"
    STATIC_ABSTRACT_INTERPRETATION = "static_abstract_interpretation"

    # === Common Methods Across Levels ===
    REQUIREMENTS_BASED_TEST = "requirements_based_test"
    INTERFACE_TEST = "interface_test"
    FAULT_INJECTION_TEST = "fault_injection_test"
    RESOURCE_USAGE_EVALUATION = "resource_usage_evaluation"
    BACK_TO_BACK_COMPARISON = "back_to_back_comparison"

    # === Integration Level Additional Methods (ISO-26262-6 Chapter 10) ===
    CONTROL_DATA_FLOW_VERIFICATION = "control_data_flow_verification"

    # === System Level Methods (ISO-26262-4 Chapter 7.4.2) ===
    PERFORMANCE_TEST = "performance_test"
    EXTERNAL_INTERFACE_TEST = "external_interface_test"
    INTERNAL_INTERFACE_TEST = "internal_interface_test"
    INTERFACE_CONSISTENCY_CHECK = "interface_consistency_check"
    ERROR_GUESSING_TEST = "error_guessing_test"
    RESOURCE_USAGE_TEST = "resource_usage_test"
    STRESS_TEST = "stress_test"
    INTERACTION_COMMUNICATION_TEST = "interaction_communication_test"
    ENVIRONMENTAL_INTERFERENCE_TEST = "environmental_interference_test"

    # === Vehicle Level Methods (ISO-26262-4 Chapter 7.4.3) ===
    LONG_TERM_TEST = "long_term_test"
    REAL_LIFE_USER_TEST = "real_life_user_test"
    FIELD_EXPERIENCE_TEST = "field_experience_test"

    # === Legacy/Backward Compatibility ===
    BOUNDARY_VALUE_ANALYSIS = "boundary_value_analysis"
    EQUIVALENCE_CLASS_PARTITIONING = "equivalence_class_partitioning"
    INTENDED_FUNCTIONALITY = "intended_functionality"


# ISO 26262 Method-to-Aspect Validation Mapping
# Maps each verification aspect to its allowed test methods per ISO 26262 standard
VERIFICATION_METHOD_MAPPING: dict[VerificationAspect, set[TestMethod]] = {
    # === Software Level (ISO-26262-6) ===
    # Chapter 9: Unit verification
    VerificationAspect.UNIT_VERIFICATION: {
        TestMethod.WALK_THROUGH,
        TestMethod.PAIR_PROGRAMMING,
        TestMethod.INSPECTION,
        TestMethod.SEMI_FORMAL_VERIFICATION,
        TestMethod.FORMAL_VERIFICATION,
        TestMethod.CONTROL_FLOW_ANALYSIS,
        TestMethod.DATA_FLOW_ANALYSIS,
        TestMethod.STATIC_CODE_ANALYSIS,
        TestMethod.STATIC_ABSTRACT_INTERPRETATION,
        TestMethod.REQUIREMENTS_BASED_TEST,
        TestMethod.INTERFACE_TEST,
        TestMethod.FAULT_INJECTION_TEST,
        TestMethod.RESOURCE_USAGE_EVALUATION,
        TestMethod.BACK_TO_BACK_COMPARISON,
    },
    # Chapter 10: Integration verification
    VerificationAspect.INTEGRATION_VERIFICATION: {
        TestMethod.REQUIREMENTS_BASED_TEST,
        TestMethod.INTERFACE_TEST,
        TestMethod.FAULT_INJECTION_TEST,
        TestMethod.RESOURCE_USAGE_EVALUATION,
        TestMethod.BACK_TO_BACK_COMPARISON,
        TestMethod.CONTROL_DATA_FLOW_VERIFICATION,
        TestMethod.STATIC_CODE_ANALYSIS,
        TestMethod.STATIC_ABSTRACT_INTERPRETATION,
    },
    # Chapter 11: Embedded software verification
    VerificationAspect.EMBEDDED_SOFTWARE_VERIFICATION: {
        TestMethod.REQUIREMENTS_BASED_TEST,
        TestMethod.FAULT_INJECTION_TEST,
    },
    # === HW-SW Level (ISO-26262-4 Chapter 7.4.2) ===
    VerificationAspect.HW_SW_TECHNICAL_SAFETY_REQUIREMENTS: {
        TestMethod.REQUIREMENTS_BASED_TEST,
        TestMethod.FAULT_INJECTION_TEST,
        TestMethod.BACK_TO_BACK_COMPARISON,
    },
    VerificationAspect.HW_SW_SAFETY_MECHANISM_PERFORMANCE: {
        TestMethod.BACK_TO_BACK_COMPARISON,
        TestMethod.PERFORMANCE_TEST,
    },
    VerificationAspect.HW_SW_EXTERNAL_INTERFACES: {
        TestMethod.EXTERNAL_INTERFACE_TEST,
        TestMethod.INTERFACE_CONSISTENCY_CHECK,
    },
    VerificationAspect.HW_SW_INTERNAL_INTERFACES: {
        TestMethod.INTERNAL_INTERFACE_TEST,
        TestMethod.INTERFACE_CONSISTENCY_CHECK,
    },
    VerificationAspect.HW_SW_INTERFACE_CONSISTENCY: {
        TestMethod.INTERFACE_CONSISTENCY_CHECK,
    },
    VerificationAspect.HW_SW_SAFETY_MECHANISM_EFFECTIVENESS: {
        TestMethod.FAULT_INJECTION_TEST,
        TestMethod.ERROR_GUESSING_TEST,
    },
    VerificationAspect.HW_SW_ROBUSTNESS: {
        TestMethod.RESOURCE_USAGE_TEST,
        TestMethod.STRESS_TEST,
    },
    # === System Level (ISO-26262-4 Chapter 7.4.2) ===
    VerificationAspect.SYSTEM_FUNCTIONAL_TECHNICAL_SAFETY: {
        TestMethod.REQUIREMENTS_BASED_TEST,
        TestMethod.FAULT_INJECTION_TEST,
        TestMethod.BACK_TO_BACK_COMPARISON,
    },
    VerificationAspect.SYSTEM_SAFETY_MECHANISM_PERFORMANCE: {
        TestMethod.BACK_TO_BACK_COMPARISON,
        TestMethod.FAULT_INJECTION_TEST,
        TestMethod.PERFORMANCE_TEST,
        TestMethod.ERROR_GUESSING_TEST,
        TestMethod.FIELD_EXPERIENCE_TEST,
    },
    VerificationAspect.SYSTEM_EXTERNAL_INTERFACES: {
        TestMethod.EXTERNAL_INTERFACE_TEST,
        TestMethod.INTERFACE_CONSISTENCY_CHECK,
        TestMethod.INTERACTION_COMMUNICATION_TEST,
    },
    VerificationAspect.SYSTEM_INTERNAL_INTERFACES: {
        TestMethod.INTERNAL_INTERFACE_TEST,
        TestMethod.INTERFACE_CONSISTENCY_CHECK,
        TestMethod.INTERACTION_COMMUNICATION_TEST,
    },
    VerificationAspect.SYSTEM_INTERFACE_CONSISTENCY: {
        TestMethod.INTERFACE_CONSISTENCY_CHECK,
    },
    VerificationAspect.SYSTEM_INTERACTION_COMMUNICATION: {
        TestMethod.INTERACTION_COMMUNICATION_TEST,
    },
    VerificationAspect.SYSTEM_ROBUSTNESS: {
        TestMethod.RESOURCE_USAGE_TEST,
        TestMethod.STRESS_TEST,
        TestMethod.ENVIRONMENTAL_INTERFERENCE_TEST,
    },
    # === Vehicle Level (ISO-26262-4 Chapter 7.4.3) ===
    VerificationAspect.VEHICLE_FUNCTIONAL_SAFETY_REQUIREMENTS: {
        TestMethod.REQUIREMENTS_BASED_TEST,
        TestMethod.FAULT_INJECTION_TEST,
        TestMethod.LONG_TERM_TEST,
        TestMethod.REAL_LIFE_USER_TEST,
    },
    VerificationAspect.VEHICLE_SAFETY_MECHANISM_PERFORMANCE: {
        TestMethod.PERFORMANCE_TEST,
        TestMethod.LONG_TERM_TEST,
        TestMethod.REAL_LIFE_USER_TEST,
        TestMethod.FAULT_INJECTION_TEST,
        TestMethod.ERROR_GUESSING_TEST,
        TestMethod.FIELD_EXPERIENCE_TEST,
    },
    VerificationAspect.VEHICLE_INTERNAL_INTERFACES: {
        TestMethod.INTERNAL_INTERFACE_TEST,
        TestMethod.INTERACTION_COMMUNICATION_TEST,
    },
    VerificationAspect.VEHICLE_EXTERNAL_INTERFACES: {
        TestMethod.EXTERNAL_INTERFACE_TEST,
        TestMethod.INTERACTION_COMMUNICATION_TEST,
    },
    VerificationAspect.VEHICLE_INTERACTION_COMMUNICATION: {
        TestMethod.INTERACTION_COMMUNICATION_TEST,
    },
    VerificationAspect.VEHICLE_ROBUSTNESS: {
        TestMethod.RESOURCE_USAGE_TEST,
        TestMethod.STRESS_TEST,
        TestMethod.ENVIRONMENTAL_INTERFERENCE_TEST,
        TestMethod.LONG_TERM_TEST,
    },
}


def is_method_valid_for_aspect(method: TestMethod, aspect: VerificationAspect) -> bool:
    """
    Validate if a test method is allowed for a verification aspect per ISO 26262.

    Args:
        method: The test method to validate
        aspect: The verification aspect to check against

    Returns:
        True if the method is valid for the aspect, False otherwise
    """
    allowed_methods = VERIFICATION_METHOD_MAPPING.get(aspect, set())
    return method in allowed_methods


def get_valid_methods_for_aspect(aspect: VerificationAspect) -> set[TestMethod]:
    """
    Get all valid test methods for a verification aspect per ISO 26262.

    Args:
        aspect: The verification aspect to get methods for

    Returns:
        Set of valid test methods for the aspect
    """
    return VERIFICATION_METHOD_MAPPING.get(aspect, set()).copy()


def suggest_aspect_for_method(method: TestMethod) -> set[VerificationAspect]:
    """
    Get all verification aspects that allow a specific test method.

    Args:
        method: The test method to find aspects for

    Returns:
        Set of verification aspects that allow the method
    """
    valid_aspects = set()
    for aspect, methods in VERIFICATION_METHOD_MAPPING.items():
        if method in methods:
            valid_aspects.add(aspect)
    return valid_aspects


# ======================== SAFETY OBJECT BASE CLASS ========================


class SafetyObject(ABC):
    """Abstract base class for all ISO26262 safety objects."""

    @abstractmethod
    def to_xml_attributes(
        self,
        test_method: TestMethod,
        test_level: TestLevel,
        verification_aspect: VerificationAspect,
    ) -> dict[str, str]:
        """Convert safety object to XML attributes for JUnit output."""
        pass

    @abstractmethod
    def get_object_type(self) -> str:
        """Get the type of safety object."""
        pass


# ======================== INTERFACE TYPES ========================


class InterfaceType(str, Enum):
    """Interface type enumeration."""

    EXTERNAL = "external"
    INTERNAL = "internal"


# ======================== SAFETY MECHANISM TYPES ========================


class MechanismType(str, Enum):
    """Safety mechanism type enumeration."""

    MONITORING = "monitoring"
    CONTROL = "control"
    DIAGNOSTIC = "diagnostic"
    REDUNDANCY = "redundancy"
    ISOLATION = "isolation"
    RECOVERY = "recovery"


# ======================== SAFETY OBJECT IMPLEMENTATIONS ========================


@dataclass
class Interface(SafetyObject):
    """Interface safety object for ISO26262 testing.

    Represents an interface (internal or external) that requires verification.
    Test method, verification aspect, and test level are specified in the @iso26262 decorator.
    """

    object_id: str
    asil: AsilLevel
    description: str
    interface_type: InterfaceType
    safety_goal: str | None = None

    def get_object_type(self) -> str:
        """Get the type of safety object."""
        return "interface"

    def to_xml_attributes(
        self,
        test_method: TestMethod,
        test_level: TestLevel,
        verification_aspect: VerificationAspect,
    ) -> dict[str, str]:
        """Convert interface to XML attributes for JUnit output."""
        attrs = {
            "id": self.object_id,
            "asil": self.asil.value,
            "type": "interface",
            "interface-type": self.interface_type.value,
            "test-method": test_method.value,
            "test-level": test_level.value,
            "verification-aspect": verification_aspect.value,
        }
        if self.safety_goal:
            attrs["safety-goal"] = self.safety_goal
        return attrs


@dataclass
class SafetyMechanism(SafetyObject):
    """Safety mechanism safety object for ISO26262 testing.

    Represents a safety mechanism that implements safety functions.
    Test method, verification aspect, and test level are specified in the @iso26262 decorator.
    """

    object_id: str
    asil: AsilLevel
    description: str
    mechanism_type: MechanismType
    safety_goal: str | None = None

    def get_object_type(self) -> str:
        """Get the type of safety object."""
        return "safety_mechanism"

    def to_xml_attributes(
        self,
        test_method: TestMethod,
        test_level: TestLevel,
        verification_aspect: VerificationAspect,
    ) -> dict[str, str]:
        """Convert safety mechanism to XML attributes for JUnit output."""
        attrs = {
            "id": self.object_id,
            "asil": self.asil.value,
            "type": "safety_mechanism",
            "mechanism-type": self.mechanism_type.value,
            "test-method": test_method.value,
            "test-level": test_level.value,
            "verification-aspect": verification_aspect.value,
        }
        if self.safety_goal:
            attrs["safety-goal"] = self.safety_goal
        return attrs


@dataclass
class SafetyRequirement(SafetyObject):
    """Safety requirement that can be tested.

    Represents an ISO26262 safety requirement with its associated metadata
    that will be embedded in JUnit XML reports.
    Test method, verification aspect, and test level are specified in the @iso26262 decorator.
    """

    object_id: str
    asil: AsilLevel
    description: str
    requirement_level: RequirementLevel
    safety_goal: str | None = None
    parent_requirement: str | None = None

    def get_object_type(self) -> str:
        """Get the type of safety object."""
        return "requirement"

    def to_xml_attributes(
        self,
        test_method: TestMethod,
        test_level: TestLevel,
        verification_aspect: VerificationAspect,
    ) -> dict[str, str]:
        """Convert safety requirement to XML attributes for JUnit output."""
        attrs = {
            "id": self.object_id,
            "asil": self.asil.value,
            "type": "requirement",
            "test-method": test_method.value,
            "test-level": test_level.value,
            "requirement-level": self.requirement_level.value,
            "verification-aspect": verification_aspect.value,
        }
        if self.safety_goal:
            attrs["safety-goal"] = self.safety_goal
        if self.parent_requirement:
            attrs["parent-requirement"] = self.parent_requirement
        return attrs


# ======================== TYPE ALIAS FOR ALL SAFETY OBJECTS ========================

SafetyObjectType = Union[SafetyRequirement, Interface, SafetyMechanism]
