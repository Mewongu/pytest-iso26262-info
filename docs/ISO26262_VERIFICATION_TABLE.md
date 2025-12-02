# ISO 26262 Verification Methods - Comprehensive Reference Table

This table provides a complete mapping of ISO 26262 verification methods organized by test level and verification aspect.

## Quick Reference Table

| Level | ISO Reference | Verification Aspect | Test Methods | Plugin Usage |
|-------|---------------|-------------------|-------------|-------------|
| **Unit** | ISO-26262-6 Ch.9 | Unit Verification | • Walk-through<br>• Pair programming<br>• Inspection<br>• Semi-formal verification<br>• Formal verification<br>• Control flow analysis<br>• Data flow analysis<br>• Static code analysis<br>• Static analyses (abstract interpretation)<br>• Requirements-based test<br>• Interface test<br>• Fault injection test<br>• Resource usage evaluation<br>• Back-to-back comparison | `TestLevel.UNIT`<br>`VerificationAspect.UNIT_VERIFICATION` |
| **Integration** | ISO-26262-6 Ch.10 | Integration Verification | • Requirements-based test<br>• Interface test<br>• Fault injection test<br>• Resource usage evaluation<br>• Back-to-back comparison<br>• Control/data flow verification<br>• Static code analysis<br>• Static analyses (abstract interpretation) | `TestLevel.INTEGRATION`<br>`VerificationAspect.INTEGRATION_VERIFICATION` |
| **Embedded** | ISO-26262-6 Ch.11 | Embedded Software Verification | • Requirements-based test<br>• Fault injection test | `TestLevel.EMBEDDED`<br>`VerificationAspect.EMBEDDED_SOFTWARE_VERIFICATION` |
| **System HW-SW** | ISO-26262-4 Ch.7.4.2 | Technical Safety Requirements | • Requirements-based test<br>• Fault injection test<br>• Back-to-back test | `TestLevel.SYSTEM_HW_SW`<br>`VerificationAspect.TECHNICAL_SAFETY_REQUIREMENTS` |
| **System HW-SW** | ISO-26262-4 Ch.7.4.2 | Safety Mechanism Performance | • Back-to-back test<br>• Performance test | `TestLevel.SYSTEM_HW_SW`<br>`VerificationAspect.SAFETY_MECHANISM_PERFORMANCE` |
| **System HW-SW** | ISO-26262-4 Ch.7.4.2 | Interface Implementation | • External interfaces test<br>• Internal interfaces test<br>• Interface consistency check | `TestLevel.SYSTEM_HW_SW`<br>`VerificationAspect.INTERFACE_IMPLEMENTATION` |
| **System HW-SW** | ISO-26262-4 Ch.7.4.2 | Safety Mechanism Effectiveness | • Fault injection test<br>• Error guessing test | `TestLevel.SYSTEM_HW_SW`<br>`VerificationAspect.SAFETY_MECHANISM_EFFECTIVENESS` |
| **System HW-SW** | ISO-26262-4 Ch.7.4.2 | Robustness | • Resource usage test<br>• Stress test | `TestLevel.SYSTEM_HW_SW`<br>`VerificationAspect.ROBUSTNESS` |
| **System** | ISO-26262-4 Ch.7.4.2 | Functional Safety Requirements | • Requirements-based test<br>• Fault injection test<br>• Back-to-back test | `TestLevel.SYSTEM`<br>`VerificationAspect.FUNCTIONAL_SAFETY_REQUIREMENTS` |
| **System** | ISO-26262-4 Ch.7.4.2 | Safety Mechanism Performance | • Back-to-back test<br>• Fault injection test<br>• Performance test<br>• Error guessing test<br>• Field experience test | `TestLevel.SYSTEM`<br>`VerificationAspect.SAFETY_MECHANISM_PERFORMANCE` |
| **System** | ISO-26262-4 Ch.7.4.2 | Interface Implementation | • External interfaces test<br>• Internal interfaces test<br>• Interface consistency check<br>• Interaction/communication test | `TestLevel.SYSTEM`<br>`VerificationAspect.INTERFACE_IMPLEMENTATION` |
| **System** | ISO-26262-4 Ch.7.4.2 | Robustness | • Resource usage test<br>• Stress test<br>• Environmental interference test | `TestLevel.SYSTEM`<br>`VerificationAspect.ROBUSTNESS` |
| **Vehicle** | ISO-26262-4 Ch.7.4.3 | Functional Safety Requirements | • Requirements-based test<br>• Fault injection test<br>• Long-term test<br>• Real-life user test | `TestLevel.VEHICLE`<br>`VerificationAspect.FUNCTIONAL_SAFETY_REQUIREMENTS` |
| **Vehicle** | ISO-26262-4 Ch.7.4.3 | Safety Mechanism Performance | • Performance test<br>• Long-term test<br>• Real-life user test<br>• Fault injection test<br>• Error guessing test<br>• Field experience test | `TestLevel.VEHICLE`<br>`VerificationAspect.SAFETY_MECHANISM_PERFORMANCE` |
| **Vehicle** | ISO-26262-4 Ch.7.4.3 | Interface Implementation | • Internal interfaces test<br>• External interfaces test<br>• Interaction/communication test | `TestLevel.VEHICLE`<br>`VerificationAspect.INTERFACE_IMPLEMENTATION` |
| **Vehicle** | ISO-26262-4 Ch.7.4.3 | Robustness | • Resource usage test<br>• Stress test<br>• Environmental interference test<br>• Long-term test | `TestLevel.VEHICLE`<br>`VerificationAspect.ROBUSTNESS` |

## Test Method Mapping to Plugin Enums

| ISO Test Method | Plugin Enum Value |
|----------------|------------------|
| Walk-through | `TestMethod.WALK_THROUGH` |
| Pair programming | `TestMethod.PAIR_PROGRAMMING` |
| Inspection | `TestMethod.INSPECTION` |
| Semi-formal verification | `TestMethod.SEMI_FORMAL_VERIFICATION` |
| Formal verification | `TestMethod.FORMAL_VERIFICATION` |
| Control flow analysis | `TestMethod.CONTROL_FLOW_ANALYSIS` |
| Data flow analysis | `TestMethod.DATA_FLOW_ANALYSIS` |
| Static code analysis | `TestMethod.STATIC_CODE_ANALYSIS` |
| Static analyses (abstract interpretation) | `TestMethod.STATIC_ABSTRACT_INTERPRETATION` |
| Requirements-based test | `TestMethod.REQUIREMENTS_BASED_TEST` |
| Interface test | `TestMethod.INTERFACE_TEST` |
| Fault injection test | `TestMethod.FAULT_INJECTION_TEST` |
| Resource usage evaluation | `TestMethod.RESOURCE_USAGE_EVALUATION` |
| Back-to-back comparison | `TestMethod.BACK_TO_BACK_COMPARISON` |
| Control/data flow verification | `TestMethod.CONTROL_DATA_FLOW_VERIFICATION` |
| Performance test | `TestMethod.PERFORMANCE_TEST` |
| External interfaces test | `TestMethod.EXTERNAL_INTERFACE_TEST` |
| Internal interfaces test | `TestMethod.INTERNAL_INTERFACE_TEST` |
| Interface consistency check | `TestMethod.INTERFACE_CONSISTENCY_CHECK` |
| Error guessing test | `TestMethod.ERROR_GUESSING_TEST` |
| Resource usage test | `TestMethod.RESOURCE_USAGE_TEST` |
| Stress test | `TestMethod.STRESS_TEST` |
| Interaction/communication test | `TestMethod.INTERACTION_COMMUNICATION_TEST` |
| Environmental interference test | `TestMethod.ENVIRONMENTAL_INTERFERENCE_TEST` |
| Long-term test | `TestMethod.LONG_TERM_TEST` |
| Real-life user test | `TestMethod.REAL_LIFE_USER_TEST` |
| Field experience test | `TestMethod.FIELD_EXPERIENCE_TEST` |

## Usage Examples by Level

### Unit Level Testing (ISO-26262-6 Chapter 9)
```python
unit_requirement = SafetyRequirement(
    object_id="SSR-001",
    asil=AsilLevel.ASIL_D,
    description="Temperature validation function",
    requirement_level=RequirementLevel.SOFTWARE,
    safety_goal="Prevent thermal damage",
    test_level=TestLevel.UNIT,
    test_method=TestMethod.STATIC_CODE_ANALYSIS,
    verification_aspect=VerificationAspect.UNIT_VERIFICATION
)
```

### System Level Testing (ISO-26262-4 Chapter 7.4.2)
```python
system_requirement = SafetyRequirement(
    object_id="TSR-001",
    asil=AsilLevel.ASIL_C,
    description="Thermal protection system",
    requirement_level=RequirementLevel.TECHNICAL,
    safety_goal="System thermal safety",
    test_level=TestLevel.SYSTEM,
    test_method=TestMethod.PERFORMANCE_TEST,
    verification_aspect=VerificationAspect.SAFETY_MECHANISM_PERFORMANCE
)
```

### Vehicle Level Testing (ISO-26262-4 Chapter 7.4.3)
```python
vehicle_requirement = SafetyRequirement(
    object_id="FSR-001",
    asil=AsilLevel.ASIL_B,
    description="Vehicle thermal management",
    requirement_level=RequirementLevel.FUNCTIONAL,
    safety_goal="Vehicle-level thermal safety",
    test_level=TestLevel.VEHICLE,
    test_method=TestMethod.LONG_TERM_TEST,
    verification_aspect=VerificationAspect.FUNCTIONAL_SAFETY_REQUIREMENTS
)
```

This comprehensive mapping ensures that pytest test annotations accurately reflect the specific ISO 26262 verification approach being implemented.