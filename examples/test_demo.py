"""
Comprehensive demonstration of pytest-iso26262-info plugin with ISO26262 compliance.

This example showcases the full range of ISO 26262 test levels and verification methods
as defined in ISO-26262-6:2018 (chapters 9, 10, 11) and ISO-26262-4:2018 (chapter 7).

The examples cover:
- Unit level verification (Chapter 9)
- Integration level verification (Chapter 10)
- Embedded software verification (Chapter 11)
- System-level verification (Chapter 7.4.2)
- Vehicle-level verification (Chapter 7.4.3)

Run with:
    pytest examples/test_demo.py --junitxml=results.xml -v
"""

from pytest_iso26262_info import (
    AsilLevel,
    RequirementLevel,
    SafetyRequirement,
    TestLevel,
    TestMethod,
    VerificationAspect,
    iso26262,
)

# ==================== UNIT LEVEL (ISO-26262-6 Chapter 9) ====================
# Software unit verification

unit_requirement_static = SafetyRequirement(
    object_id="SSR-001-UNIT",
    asil=AsilLevel.ASIL_D,
    description="Temperature validation function unit implementation",
    requirement_level=RequirementLevel.SOFTWARE,
    safety_goal="Prevent thermal damage through input validation",
    test_level=TestLevel.UNIT,
    test_method=TestMethod.STATIC_CODE_ANALYSIS,
    verification_aspect=VerificationAspect.UNIT_VERIFICATION,
)

unit_requirement_requirements = SafetyRequirement(
    object_id="SSR-002-UNIT",
    asil=AsilLevel.ASIL_C,
    description="Thermal protection algorithm unit logic",
    requirement_level=RequirementLevel.SOFTWARE,
    safety_goal="Algorithmic thermal protection",
    test_level=TestLevel.UNIT,
    test_method=TestMethod.REQUIREMENTS_BASED_TEST,
    verification_aspect=VerificationAspect.UNIT_VERIFICATION,
)

# ================ INTEGRATION LEVEL (ISO-26262-6 Chapter 10) =================
# Software integration and verification

integration_requirement = SafetyRequirement(
    object_id="SSR-003-INT",
    asil=AsilLevel.ASIL_D,
    description="Thermal sensor interface integration",
    requirement_level=RequirementLevel.SOFTWARE,
    safety_goal="Reliable thermal sensor communication",
    test_level=TestLevel.INTEGRATION,
    test_method=TestMethod.INTERFACE_TEST,
    verification_aspect=VerificationAspect.INTEGRATION_VERIFICATION,
    parent_requirement="SSR-001-UNIT",
)

# ================= EMBEDDED LEVEL (ISO-26262-6 Chapter 11) ==================
# Testing of embedded software

embedded_requirement = SafetyRequirement(
    object_id="ESR-004-EMB",
    asil=AsilLevel.ASIL_D,
    description="Embedded thermal monitoring firmware",
    requirement_level=RequirementLevel.SOFTWARE,
    safety_goal="Real-time thermal monitoring in embedded context",
    test_level=TestLevel.EMBEDDED,
    test_method=TestMethod.FAULT_INJECTION_TEST,
    verification_aspect=VerificationAspect.EMBEDDED_SOFTWARE_VERIFICATION,
)

# ============= SYSTEM HW-SW LEVEL (ISO-26262-4 Chapter 7.4.2) ===============
# Hardware-software integration and testing

system_hw_sw_requirement = SafetyRequirement(
    object_id="TSR-005-HWSW",
    asil=AsilLevel.ASIL_D,
    description="Hardware-software thermal protection interface",
    requirement_level=RequirementLevel.TECHNICAL,
    safety_goal="Hardware-software thermal safety integration",
    test_level=TestLevel.SYSTEM_HW_SW,
    test_method=TestMethod.PERFORMANCE_TEST,
    verification_aspect=VerificationAspect.HW_SW_SAFETY_MECHANISM_PERFORMANCE,
)

system_robustness_requirement = SafetyRequirement(
    object_id="TSR-006-ROBUST",
    asil=AsilLevel.ASIL_C,
    description="System robustness under thermal stress conditions",
    requirement_level=RequirementLevel.TECHNICAL,
    safety_goal="System thermal robustness",
    test_level=TestLevel.SYSTEM_HW_SW,
    test_method=TestMethod.STRESS_TEST,
    verification_aspect=VerificationAspect.HW_SW_ROBUSTNESS,
)

# =============== SYSTEM LEVEL (ISO-26262-4 Chapter 7.4.2) ==================
# System integration and testing

system_requirement = SafetyRequirement(
    object_id="FSR-007-SYS",
    asil=AsilLevel.ASIL_D,
    description="System-level thermal protection functionality",
    requirement_level=RequirementLevel.FUNCTIONAL,
    safety_goal="Complete system thermal safety",
    test_level=TestLevel.SYSTEM,
    test_method=TestMethod.REQUIREMENTS_BASED_TEST,
    verification_aspect=VerificationAspect.SYSTEM_FUNCTIONAL_TECHNICAL_SAFETY,
)

# =============== VEHICLE LEVEL (ISO-26262-4 Chapter 7.4.3) =================
# Vehicle integration and testing

vehicle_requirement = SafetyRequirement(
    object_id="FSR-008-VEH",
    asil=AsilLevel.ASIL_B,
    description="Vehicle-level thermal management under real-world conditions",
    requirement_level=RequirementLevel.FUNCTIONAL,
    safety_goal="Vehicle thermal safety in operational environment",
    test_level=TestLevel.VEHICLE,
    test_method=TestMethod.REAL_LIFE_USER_TEST,
    verification_aspect=VerificationAspect.VEHICLE_FUNCTIONAL_SAFETY_REQUIREMENTS,
)


# ======================= UNIT LEVEL TESTS ===========================


@iso26262([unit_requirement_static])
def test_unit_static_code_analysis():
    """Unit test: Static code analysis of temperature validation function (ISO-26262-6 Ch.9)."""
    # Simulate static analysis verification of temperature validation logic
    temperature_value = 75.5
    # Unit-level validation: input range checking
    assert validate_temperature_unit(temperature_value) is True
    # Verify edge cases at unit level
    assert validate_temperature_unit(-41.0) is False  # Below valid range
    assert validate_temperature_unit(151.0) is False  # Above valid range


@iso26262([unit_requirement_requirements])
def test_unit_requirements_based():
    """Unit test: Requirements-based testing of thermal algorithm unit (ISO-26262-6 Ch.9)."""
    # Requirements-based unit testing of thermal protection algorithm
    test_temperatures = [83.0, 85.0, 87.0]  # Around threshold
    for temp in test_temperatures:
        result = thermal_protection_algorithm_unit(temp)
        if temp >= 85.0:
            assert result == "ACTIVATE_PROTECTION"
        else:
            assert result == "NORMAL_OPERATION"


# ==================== INTEGRATION LEVEL TESTS =======================


@iso26262([integration_requirement])
def test_integration_interface():
    """Integration test: Interface testing of thermal sensor communication (ISO-26262-6 Ch.10)."""
    # Integration-level interface testing between sensor and processing units
    sensor_data = {"temperature": 82.0, "timestamp": 1234567890, "sensor_id": "TEMP_01"}

    # Test interface contract and data flow
    processed_data = thermal_sensor_interface(sensor_data)
    assert processed_data["status"] == "VALID"
    assert processed_data["processed_temperature"] == 82.0
    assert "error" not in processed_data


# ===================== EMBEDDED LEVEL TESTS ===========================


@iso26262([embedded_requirement])
def test_embedded_fault_injection():
    """Embedded test: Fault injection testing of firmware (ISO-26262-6 Ch.11)."""
    # Embedded software fault injection testing
    normal_operation = embedded_thermal_monitor()
    assert normal_operation["status"] == "OPERATIONAL"

    # Inject sensor fault and verify fail-safe behavior
    with sensor_fault_context("SENSOR_DISCONNECTED"):
        fault_response = embedded_thermal_monitor()
        assert fault_response["status"] == "FAIL_SAFE"
        assert fault_response["protection_active"] is True


# =================== SYSTEM HW-SW LEVEL TESTS ========================


@iso26262([system_hw_sw_requirement])
def test_system_hw_sw_performance():
    """System HW-SW test: Performance testing of thermal protection (ISO-26262-4 Ch.7.4.2)."""
    # Hardware-software integration performance testing
    start_time = get_current_time()

    # Trigger thermal event and measure response time
    trigger_thermal_event(temperature=90.0)
    response_time = measure_protection_response_time()

    # Verify performance requirement: response within 100ms
    assert response_time < 0.1, f"Response time {response_time}s exceeds 100ms requirement"
    assert get_protection_status() == "ACTIVE"


@iso26262([system_robustness_requirement])
def test_system_robustness_stress():
    """System HW-SW test: Stress testing for robustness (ISO-26262-4 Ch.7.4.2)."""
    # System robustness under stress conditions
    stress_conditions = [
        {"temperature": 95.0, "duration": 10.0},
        {"temperature": 100.0, "duration": 5.0},
        {"temperature": 110.0, "duration": 2.0},
    ]

    for condition in stress_conditions:
        apply_stress_condition(condition)
        system_status = check_system_integrity()
        assert system_status["thermal_protection"] == "ACTIVE"
        assert system_status["system_integrity"] == "MAINTAINED"


# ======================= SYSTEM LEVEL TESTS ===========================


@iso26262([system_requirement])
def test_system_functional_requirements():
    """System test: Functional safety requirements verification (ISO-26262-4 Ch.7.4.2)."""
    # System-level functional safety requirements testing
    system_state = initialize_thermal_system()
    assert system_state["initialization"] == "SUCCESS"

    # Test complete thermal protection chain
    inject_temperature_scenario([70.0, 80.0, 90.0, 85.0, 75.0])
    protection_events = get_protection_event_log()

    # Verify protection activated at 90°C and deactivated properly
    assert any(
        event["trigger_temp"] == 90.0 and event["action"] == "ACTIVATE"
        for event in protection_events
    )
    assert system_state["final_status"] == "SAFE"


# ====================== VEHICLE LEVEL TESTS ============================


@iso26262([vehicle_requirement])
def test_vehicle_real_life_conditions():
    """Vehicle test: Real-life user testing conditions (ISO-26262-4 Ch.7.4.3)."""
    # Vehicle-level testing under real-world operational scenarios
    real_world_scenarios = [
        {"scenario": "city_driving", "ambient_temp": 35.0, "duration": 30.0},
        {"scenario": "highway_driving", "ambient_temp": 25.0, "duration": 60.0},
        {"scenario": "stop_and_go", "ambient_temp": 40.0, "duration": 45.0},
    ]

    for scenario in real_world_scenarios:
        vehicle_response = simulate_vehicle_scenario(scenario)

        # Verify vehicle-level thermal management
        assert vehicle_response["thermal_management"] == "EFFECTIVE"
        assert vehicle_response["user_safety"] == "MAINTAINED"
        assert (
            "thermal_warnings" not in vehicle_response or vehicle_response["thermal_warnings"] == []
        )


# ===================== INTEGRATION TEST EXAMPLE ========================


@iso26262([unit_requirement_static, integration_requirement, system_requirement])
def test_complete_thermal_chain_integration():
    """Multi-level integration test spanning Unit → Integration → System levels."""
    # Test complete chain from unit validation to system response

    # Unit level: Input validation
    raw_temperature = 88.0
    assert validate_temperature_unit(raw_temperature) is True

    # Integration level: Interface processing
    sensor_data = {"temperature": raw_temperature, "timestamp": get_timestamp()}
    processed_data = thermal_sensor_interface(sensor_data)
    assert processed_data["status"] == "VALID"

    # System level: Complete protection response
    system_response = execute_thermal_protection_chain(processed_data)
    assert system_response["protection_activated"] is True
    assert system_response["system_safe"] is True


def test_normal_test_without_iso26262():
    """Regular test without ISO26262 annotation for comparison."""
    # This test will not have ISO26262 information in the XML
    assert True


# =================== MOCK FUNCTIONS FOR DEMONSTRATION ======================
# These mock functions simulate the actual thermal protection system components
# that would be implemented in a real ISO26262-compliant system


# Unit level mock functions
def validate_temperature_unit(temperature):
    """Mock unit-level temperature validation function."""
    if temperature is None:
        return False
    return -40.0 <= temperature <= 150.0


def thermal_protection_algorithm_unit(temperature):
    """Mock unit-level thermal protection algorithm."""
    if temperature >= 85.0:
        return "ACTIVATE_PROTECTION"
    return "NORMAL_OPERATION"


# Integration level mock functions
def thermal_sensor_interface(sensor_data):
    """Mock thermal sensor interface for integration testing."""
    if not isinstance(sensor_data, dict) or "temperature" not in sensor_data:
        return {"status": "ERROR", "error": "Invalid sensor data"}

    temp = sensor_data["temperature"]
    if validate_temperature_unit(temp):
        return {
            "status": "VALID",
            "processed_temperature": temp,
            "timestamp": sensor_data.get("timestamp", 0),
        }
    return {"status": "INVALID", "error": "Temperature out of range"}


# Global variable to track fault injection state
_fault_injection_active = False


# Embedded level mock functions
def embedded_thermal_monitor():
    """Mock embedded thermal monitoring function."""
    global _fault_injection_active
    if _fault_injection_active:
        return {"status": "FAIL_SAFE", "protection_active": True}
    return {"status": "OPERATIONAL", "protection_active": False}


class sensor_fault_context:
    """Mock context manager for fault injection."""

    def __init__(self, fault_type):
        self.fault_type = fault_type

    def __enter__(self):
        global _fault_injection_active
        _fault_injection_active = True
        return self

    def __exit__(self, *args):
        global _fault_injection_active
        _fault_injection_active = False


# System HW-SW level mock functions
def get_current_time():
    """Mock time function."""
    import time

    return time.time()


def trigger_thermal_event(temperature):
    """Mock thermal event trigger."""
    pass


def measure_protection_response_time():
    """Mock response time measurement."""
    return 0.05  # 50ms response time


def get_protection_status():
    """Mock protection status."""
    return "ACTIVE"


def apply_stress_condition(condition):
    """Mock stress condition application."""
    pass


def check_system_integrity():
    """Mock system integrity check."""
    return {"thermal_protection": "ACTIVE", "system_integrity": "MAINTAINED"}


# System level mock functions
def initialize_thermal_system():
    """Mock system initialization."""
    return {"initialization": "SUCCESS", "final_status": "SAFE"}


def inject_temperature_scenario(temperatures):
    """Mock temperature scenario injection."""
    pass


def get_protection_event_log():
    """Mock protection event log."""
    return [
        {"trigger_temp": 90.0, "action": "ACTIVATE", "timestamp": 1234567890},
        {"trigger_temp": 75.0, "action": "DEACTIVATE", "timestamp": 1234567920},
    ]


# Vehicle level mock functions
def simulate_vehicle_scenario(scenario):
    """Mock vehicle scenario simulation."""
    return {
        "thermal_management": "EFFECTIVE",
        "user_safety": "MAINTAINED",
        "scenario_completed": True,
    }


# Multi-level integration mock functions
def get_timestamp():
    """Mock timestamp function."""
    import time

    return int(time.time())


def execute_thermal_protection_chain(processed_data):
    """Mock complete thermal protection chain execution."""
    if processed_data["status"] == "VALID":
        temp = processed_data["processed_temperature"]
        return {"protection_activated": temp >= 85.0, "system_safe": True, "response_time": 0.05}
    return {"protection_activated": True, "system_safe": False}
