"""
Emergency Braking Safety System - ISO 26262 Compliant Test Suite

System Under Test: Automatic Emergency Braking (AEB) System
- Safety Mechanism: Emergency brake activation when obstacle detected
- External Interface 1: CAN Bus communication with vehicle systems
- External Interface 2: RADAR sensor interface for obstacle detection
- System Level Testing: ISO-26262-4:2018 Chapter 7.4.2 compliance

Architecture:
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   RADAR Sensor  │───▶│  AEB Controller  │───▶│   CAN Bus       │
│   (Interface)   │    │ (Safety Mech.)   │    │  (Interface)    │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                              │
                              ▼
                       ┌─────────────────┐
                       │ Emergency Brake │
                       │   Actuator      │
                       └─────────────────┘

Run with:
    pytest examples/test_emergency_braking_system.py --junitxml=aeb_results.xml -v
"""

import time
from typing import Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum

from pytest_iso26262_info import (
    AsilLevel,
    RequirementLevel,
    SafetyRequirement,
    Interface,
    SafetyMechanism,
    InterfaceType,
    MechanismType,
    TestLevel,
    TestMethod,
    VerificationAspect,
    iso26262,
    # Test wrapper classes
    FunctionalRequirementsTest,
    ExternalInterfaceTest,
    SafetyMechanismPerformanceTest,
    FaultInjectionTest,
    RobustnessStressTest,
)


# ======================== SYSTEM REQUIREMENTS ========================

# Requirement 1: Distance monitoring and threat assessment
distance_monitoring_requirement = SafetyRequirement(
    object_id="FSR-AEB-001",
    asil=AsilLevel.ASIL_D,
    description="System shall continuously monitor forward distance and assess collision threat",
    requirement_level=RequirementLevel.FUNCTIONAL,
    safety_goal="Prevent vehicle collision through early threat detection",
)

# Requirement 2: Emergency brake activation
brake_activation_requirement = SafetyRequirement(
    object_id="FSR-AEB-002",
    asil=AsilLevel.ASIL_D,
    description="System shall activate emergency braking when collision is imminent",
    requirement_level=RequirementLevel.FUNCTIONAL,
    safety_goal="Automatic collision avoidance through emergency braking",
)

# Requirement 3: System failure handling
failure_handling_requirement = SafetyRequirement(
    object_id="FSR-AEB-003",
    asil=AsilLevel.ASIL_C,
    description="System shall handle sensor failures gracefully and notify driver",
    requirement_level=RequirementLevel.FUNCTIONAL,
    safety_goal="Safe degradation during component failures",
)

# Interface Objects
can_bus_interface = Interface(
    object_id="IF-CAN-001",
    asil=AsilLevel.ASIL_D,
    description="CAN bus communication interface for brake commands",
    interface_type=InterfaceType.EXTERNAL,
    safety_goal="Reliable brake command transmission",
)

radar_sensor_interface = Interface(
    object_id="IF-RADAR-001",
    asil=AsilLevel.ASIL_D,
    description="RADAR sensor interface for obstacle detection",
    interface_type=InterfaceType.EXTERNAL,
    safety_goal="Accurate obstacle detection for collision avoidance",
)

# Safety Mechanism Object
aeb_safety_mechanism = SafetyMechanism(
    object_id="SM-AEB-001",
    asil=AsilLevel.ASIL_D,
    description="Automatic Emergency Braking safety mechanism",
    mechanism_type=MechanismType.CONTROL,
    safety_goal="Autonomous collision avoidance through emergency braking",
)

# Robustness Requirement
system_robustness_requirement = SafetyRequirement(
    object_id="RBR-AEB-001",
    asil=AsilLevel.ASIL_C,
    description="AEB system shall maintain functionality under environmental stress",
    requirement_level=RequirementLevel.TECHNICAL,
    safety_goal="Robust operation in adverse conditions",
)


# ======================== MOCK SYSTEM COMPONENTS ========================


class SystemState(Enum):
    NORMAL = "normal"
    THREAT_DETECTED = "threat_detected"
    EMERGENCY_BRAKING = "emergency_braking"
    FAULT_DETECTED = "fault_detected"
    DEGRADED = "degraded"


class ComponentHealth(Enum):
    OK = "ok"
    WARNING = "warning"
    FAILED = "failed"


@dataclass
class RadarData:
    distance_m: float
    relative_speed_ms: float
    confidence: float
    timestamp: float
    health: ComponentHealth = ComponentHealth.OK


@dataclass
class CANMessage:
    msg_id: int
    data: bytes
    timestamp: float
    dlc: int = 8


@dataclass
class SystemStatus:
    state: SystemState
    radar_health: ComponentHealth
    can_health: ComponentHealth
    brake_pressure: float
    last_update: float


# Global system state for testing
_system_status = SystemStatus(
    state=SystemState.NORMAL,
    radar_health=ComponentHealth.OK,
    can_health=ComponentHealth.OK,
    brake_pressure=0.0,
    last_update=time.time(),
)

# Fault injection flags
_radar_fault_active = False
_can_fault_active = False
_stress_conditions = {}


# ======================== SYSTEM IMPLEMENTATION MOCKS ========================


def get_radar_data() -> RadarData:
    """Mock RADAR sensor data acquisition."""
    global _radar_fault_active, _stress_conditions

    if _radar_fault_active:
        return RadarData(
            distance_m=-1.0,  # Invalid reading
            relative_speed_ms=0.0,
            confidence=0.0,
            timestamp=time.time(),
            health=ComponentHealth.FAILED,
        )

    # Apply stress conditions
    base_distance = _stress_conditions.get("base_distance", 50.0)
    noise_factor = _stress_conditions.get("radar_noise", 1.0)

    return RadarData(
        distance_m=base_distance * noise_factor,
        relative_speed_ms=-15.0,  # Approaching obstacle
        confidence=0.95,
        timestamp=time.time(),
        health=ComponentHealth.OK,
    )


def send_can_message(message: CANMessage) -> bool:
    """Mock CAN bus message transmission."""
    global _can_fault_active, _stress_conditions

    if _can_fault_active:
        return False

    # Simulate network stress
    if _stress_conditions.get("can_latency", False):
        time.sleep(0.01)  # 10ms additional latency

    return True


def activate_emergency_braking(pressure: float) -> bool:
    """Mock emergency brake activation."""
    global _system_status

    if pressure > 0:
        _system_status.brake_pressure = pressure
        _system_status.state = SystemState.EMERGENCY_BRAKING
        return True
    return False


def assess_collision_threat(radar_data: RadarData) -> float:
    """Calculate time to collision (TTC)."""
    if radar_data.distance_m <= 0 or radar_data.relative_speed_ms >= 0:
        return float("inf")  # No threat

    return radar_data.distance_m / abs(radar_data.relative_speed_ms)


def aeb_control_loop() -> SystemStatus:
    """Main AEB system control loop."""
    global _system_status

    start_time = time.time()

    # Get sensor data
    radar_data = get_radar_data()
    _system_status.radar_health = radar_data.health

    # Check for faults
    if radar_data.health == ComponentHealth.FAILED:
        _system_status.state = SystemState.FAULT_DETECTED
        return _system_status

    # Assess threat
    ttc = assess_collision_threat(radar_data)

    if ttc < 1.5:  # Less than 1.5 seconds to collision
        _system_status.state = SystemState.THREAT_DETECTED

        # Send brake command via CAN
        brake_cmd = CANMessage(
            msg_id=0x123,
            data=b"\xff\x00\x00\x00\x00\x00\x00\x00",  # Emergency brake command
            timestamp=time.time(),
        )

        can_success = send_can_message(brake_cmd)
        if can_success:
            activate_emergency_braking(100.0)  # 100% brake pressure
        else:
            _system_status.can_health = ComponentHealth.FAILED
            _system_status.state = SystemState.FAULT_DETECTED
    else:
        _system_status.state = SystemState.NORMAL
        _system_status.brake_pressure = 0.0

    _system_status.last_update = time.time()

    # Return processing time for performance testing
    processing_time = time.time() - start_time
    _system_status.processing_time = processing_time

    return _system_status


# ======================== TEST IMPLEMENTATIONS ========================


# Requirements-Based Testing
@iso26262([FunctionalRequirementsTest(distance_monitoring_requirement)])
def test_distance_monitoring_functionality():
    """Requirement FSR-AEB-001: System shall continuously monitor forward distance."""
    reset_system()

    # Test normal monitoring
    status = aeb_control_loop()
    assert status.radar_health == ComponentHealth.OK
    assert status.state in [SystemState.NORMAL, SystemState.THREAT_DETECTED]

    # Verify distance assessment
    radar_data = get_radar_data()
    assert radar_data.distance_m > 0
    assert radar_data.confidence > 0.8

    # Test threat detection
    global _stress_conditions
    _stress_conditions["base_distance"] = 20.0  # Close obstacle
    status = aeb_control_loop()
    assert status.state in [SystemState.THREAT_DETECTED, SystemState.EMERGENCY_BRAKING]


@iso26262([FunctionalRequirementsTest(brake_activation_requirement)])
def test_emergency_brake_activation():
    """Requirement FSR-AEB-002: System shall activate emergency braking when collision is imminent."""
    reset_system()

    # Setup imminent collision scenario
    global _stress_conditions
    _stress_conditions["base_distance"] = 15.0  # Very close

    status = aeb_control_loop()

    # Verify emergency braking activated
    assert status.state == SystemState.EMERGENCY_BRAKING
    assert status.brake_pressure > 0
    assert status.brake_pressure >= 100.0  # Full braking


@iso26262([FaultInjectionTest(failure_handling_requirement)])
def test_failure_handling():
    """Requirement FSR-AEB-003: System shall handle sensor failures gracefully."""
    reset_system()

    # Inject radar sensor failure
    global _radar_fault_active
    _radar_fault_active = True

    status = aeb_control_loop()

    # Verify graceful failure handling
    assert status.state == SystemState.FAULT_DETECTED
    assert status.radar_health == ComponentHealth.FAILED
    # System should not activate brakes on sensor failure
    assert status.brake_pressure == 0.0


# External Interface Testing
@iso26262([ExternalInterfaceTest(can_bus_interface)])
def test_can_bus_interface():
    """Test CAN bus communication reliability."""
    reset_system()

    # Test normal CAN communication
    test_message = CANMessage(
        msg_id=0x456, data=b"\x01\x02\x03\x04\x05\x06\x07\x08", timestamp=time.time()
    )

    success = send_can_message(test_message)
    assert success is True

    # Test CAN fault handling
    global _can_fault_active
    _can_fault_active = True

    # Setup scenario requiring brake command
    global _stress_conditions
    _stress_conditions["base_distance"] = 15.0

    status = aeb_control_loop()

    # System should detect CAN failure
    assert status.can_health == ComponentHealth.FAILED
    assert status.state == SystemState.FAULT_DETECTED


@iso26262([ExternalInterfaceTest(radar_sensor_interface)])
def test_radar_sensor_interface():
    """Test RADAR sensor interface accuracy and reliability."""
    reset_system()

    # Test normal radar operation
    radar_data = get_radar_data()
    assert radar_data.health == ComponentHealth.OK
    assert radar_data.distance_m > 0
    assert 0.0 <= radar_data.confidence <= 1.0
    assert radar_data.timestamp > 0

    # Test radar data consistency over multiple readings
    readings = []
    for _ in range(10):
        data = get_radar_data()
        readings.append(data.distance_m)
        time.sleep(0.001)  # 1ms between readings

    # Verify readings are consistent (not wildly varying)
    variance = sum((x - sum(readings) / len(readings)) ** 2 for x in readings) / len(readings)
    assert variance < 1.0  # Low variance indicates stable readings


# Safety Mechanism Performance Testing
@iso26262([SafetyMechanismPerformanceTest(aeb_safety_mechanism)])
def test_aeb_system_response_time():
    """Performance SM-AEB-001: AEB safety mechanism response time validation."""
    reset_system()

    # Setup threat scenario
    global _stress_conditions
    _stress_conditions["base_distance"] = 20.0

    # Measure response time
    start_time = time.time()
    status = aeb_control_loop()
    response_time = time.time() - start_time

    # Verify performance requirement
    assert response_time < 0.1  # 100ms requirement
    assert status.state in [SystemState.THREAT_DETECTED, SystemState.EMERGENCY_BRAKING]

    # Test under stress conditions
    _stress_conditions["radar_noise"] = 0.9  # Add some processing load
    _stress_conditions["can_latency"] = True

    start_time = time.time()
    status = aeb_control_loop()
    stressed_response_time = time.time() - start_time

    # Should still meet performance under stress
    assert stressed_response_time < 0.15  # Allow some degradation but within limits


# System Robustness Testing
@iso26262([RobustnessStressTest(system_robustness_requirement)])
def test_system_environmental_robustness():
    """Robustness RBR-AEB-001: Maintain functionality under environmental stress."""
    reset_system()

    # Test robustness scenarios
    stress_scenarios = [
        {"base_distance": 30.0, "radar_noise": 0.8, "description": "Radar interference"},
        {"base_distance": 25.0, "can_latency": True, "description": "Network congestion"},
        {
            "base_distance": 35.0,
            "radar_noise": 0.7,
            "can_latency": True,
            "description": "Combined stress",
        },
    ]

    for scenario in stress_scenarios:
        reset_system()
        global _stress_conditions
        _stress_conditions.update(scenario)

        # System should continue functioning
        status = aeb_control_loop()
        assert status.radar_health in [ComponentHealth.OK, ComponentHealth.WARNING]
        assert status.state in [SystemState.NORMAL, SystemState.THREAT_DETECTED]

        # Verify threat detection still works
        _stress_conditions["base_distance"] = 15.0  # Force threat
        status = aeb_control_loop()
        assert status.state in [SystemState.THREAT_DETECTED, SystemState.EMERGENCY_BRAKING]


@iso26262([RobustnessStressTest(system_robustness_requirement)])
def test_system_stress_endurance():
    """Test system stability under prolonged stress."""
    reset_system()

    # Setup moderate stress conditions
    global _stress_conditions
    _stress_conditions = {"base_distance": 40.0, "radar_noise": 0.85, "can_latency": True}

    # Run multiple cycles
    successful_cycles = 0
    for cycle in range(50):
        # Vary distance to test different scenarios
        _stress_conditions["base_distance"] = 30.0 + (cycle % 20)

        status = aeb_control_loop()

        # System should remain stable
        if (
            status.radar_health != ComponentHealth.FAILED
            and status.can_health != ComponentHealth.FAILED
        ):
            successful_cycles += 1

        time.sleep(0.001)  # 1ms between cycles

    # Verify system maintained stability
    success_rate = successful_cycles / 50
    assert success_rate > 0.95  # 95% success rate under stress


# ======================== TEST HELPER FUNCTIONS ========================


def reset_system():
    """Reset system to initial state between tests."""
    global _system_status, _radar_fault_active, _can_fault_active, _stress_conditions

    _system_status = SystemStatus(
        state=SystemState.NORMAL,
        radar_health=ComponentHealth.OK,
        can_health=ComponentHealth.OK,
        brake_pressure=0.0,
        last_update=time.time(),
    )

    _radar_fault_active = False
    _can_fault_active = False
    _stress_conditions = {}


@iso26262(
    [
        FunctionalRequirementsTest(distance_monitoring_requirement),
        FunctionalRequirementsTest(brake_activation_requirement),
        ExternalInterfaceTest(can_bus_interface),
        ExternalInterfaceTest(radar_sensor_interface),
        SafetyMechanismPerformanceTest(aeb_safety_mechanism),
    ]
)
def test_complete_aeb_system_integration():
    """Comprehensive integration test covering all safety object types."""
    reset_system()

    # Test 1: Normal operation flow
    # RADAR interface provides data
    radar_data = get_radar_data()
    assert radar_data.health == ComponentHealth.OK
    assert radar_data.distance_m > 0

    # System processes data and makes decisions
    status = aeb_control_loop()
    assert status.radar_health == ComponentHealth.OK

    # Test 2: Emergency scenario with all components
    global _stress_conditions
    _stress_conditions["base_distance"] = 15.0  # Imminent collision

    start_time = time.time()
    status = aeb_control_loop()
    response_time = time.time() - start_time

    # Verify all safety objects performed correctly:
    # - Distance monitoring requirement: System detected threat
    assert status.state == SystemState.EMERGENCY_BRAKING

    # - Brake activation requirement: Emergency braking activated
    assert status.brake_pressure > 0

    # - CAN interface: Successfully transmitted brake command
    assert status.can_health == ComponentHealth.OK

    # - RADAR interface: Provided accurate distance data
    assert status.radar_health == ComponentHealth.OK

    # - AEB safety mechanism: Response time within specification
    assert response_time <= 0.1  # 100ms as per mechanism spec

    # Test 3: Verify traceability through all safety objects
    assert all(
        [
            distance_monitoring_requirement.object_id == "FSR-AEB-001",
            brake_activation_requirement.object_id == "FSR-AEB-002",
            can_bus_interface.object_id == "IF-CAN-001",
            radar_sensor_interface.object_id == "IF-RADAR-001",
            aeb_safety_mechanism.object_id == "SM-AEB-001",
        ]
    )


def test_system_integration_overview():
    """Non-ISO26262 test providing system overview."""
    reset_system()

    # Verify all components initialize correctly
    status = aeb_control_loop()
    assert status.state == SystemState.NORMAL
    assert status.radar_health == ComponentHealth.OK
    assert status.can_health == ComponentHealth.OK
    assert status.brake_pressure == 0.0


if __name__ == "__main__":
    print("Emergency Braking Safety System Test Suite")
    print("=" * 50)
    print("System Architecture:")
    print("- Safety Mechanism: Automatic Emergency Braking (AEB)")
    print("- External Interface 1: CAN Bus communication")
    print("- External Interface 2: RADAR sensor interface")
    print("- 3 System Requirements: Distance monitoring, Brake activation, Failure handling")
    print("\nISO 26262 Test Coverage:")
    print("- Requirements-based testing (3 tests)")
    print("- Fault injection testing (1 test)")
    print("- External interface testing (2 tests)")
    print("- Performance testing (1 test)")
    print("- Robustness testing (2 tests)")
    print(
        "\nRun with: pytest examples/test_emergency_braking_system.py --junitxml=aeb_results.xml -v"
    )
