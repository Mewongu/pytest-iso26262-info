# ISO 26262 Test Methods and Verification Approaches

This document maps the test methods defined in ISO 26262 to the pytest-iso26262-info plugin structure.

## Overview

The ISO 26262 standard defines specific verification methods across different levels of testing:
- **Unit Level** (ISO-26262-6:2018 Chapter 9): Software unit verification
- **Integration Level** (ISO-26262-6:2018 Chapter 10): Software integration and verification  
- **Embedded Software Level** (ISO-26262-6:2018 Chapter 11): Testing of embedded software
- **System Level** (ISO-26262-4:2018 Chapter 7): System-level testing including hardware-software integration, system integration, and vehicle integration

## Test Method Mapping Table

| Test Level | Verification Aspect | ISO Chapter | Test Methods | Plugin TestMethod Enum |
|------------|-------------------|-------------|--------------|------------------------|
| **Unit** | Software unit verification | 6.9 | Walk-through<br>Pair-programming<br>Inspection<br>Semi-formal verification<br>Formal verification<br>Control flow analysis<br>Data flow analysis<br>Static code analysis<br>Static analyses based on abstract interpretation<br>Requirements-based test<br>Interface test<br>Fault injection test<br>Resource usage evaluation<br>Back-to-back comparison test | `WALK_THROUGH`<br>`PAIR_PROGRAMMING`<br>`INSPECTION`<br>`SEMI_FORMAL_VERIFICATION`<br>`FORMAL_VERIFICATION`<br>`CONTROL_FLOW_ANALYSIS`<br>`DATA_FLOW_ANALYSIS`<br>`STATIC_CODE_ANALYSIS`<br>`STATIC_ABSTRACT_INTERPRETATION`<br>`REQUIREMENTS_BASED_TEST`<br>`INTERFACE_TEST`<br>`FAULT_INJECTION_TEST`<br>`RESOURCE_USAGE_EVALUATION`<br>`BACK_TO_BACK_COMPARISON` |
| **Integration** | Software integration verification | 6.10 | Requirements-based test<br>Interface test<br>Fault injection test<br>Resource usage evaluation<br>Back-to-back comparison test<br>Control flow and data flow verification<br>Static code analysis<br>Static analyses based on abstract interpretation | `REQUIREMENTS_BASED_TEST`<br>`INTERFACE_TEST`<br>`FAULT_INJECTION_TEST`<br>`RESOURCE_USAGE_EVALUATION`<br>`BACK_TO_BACK_COMPARISON`<br>`CONTROL_DATA_FLOW_VERIFICATION`<br>`STATIC_CODE_ANALYSIS`<br>`STATIC_ABSTRACT_INTERPRETATION` |
| **Embedded** | Embedded software testing | 6.11 | Requirements-based test<br>Fault injection test | `REQUIREMENTS_BASED_TEST`<br>`FAULT_INJECTION_TEST` |
| **System HW-SW** | Hardware-software integration | 4.7.4.2 | **Technical Safety Requirements:**<br>Requirements-based test<br>Fault injection test<br>Back-to-back test<br><br>**Safety Mechanisms Performance:**<br>Back-to-back test<br>Performance test<br><br>**Interface Implementation:**<br>External interfaces test<br>Internal interfaces test<br>Interface consistency check<br><br>**Safety Mechanism Effectiveness:**<br>Fault injection test<br>Error guessing test<br><br>**Robustness:**<br>Resource usage test<br>Stress test | `REQUIREMENTS_BASED_TEST`<br>`FAULT_INJECTION_TEST`<br>`BACK_TO_BACK_TEST`<br>`PERFORMANCE_TEST`<br>`EXTERNAL_INTERFACE_TEST`<br>`INTERNAL_INTERFACE_TEST`<br>`INTERFACE_CONSISTENCY_CHECK`<br>`ERROR_GUESSING_TEST`<br>`RESOURCE_USAGE_TEST`<br>`STRESS_TEST` |
| **System** | System integration | 4.7.4.2 | **Functional/Technical Safety Requirements:**<br>Requirements-based test<br>Fault injection test<br>Back-to-back test<br><br>**Safety Mechanisms Performance:**<br>Back-to-back test<br>Fault injection test<br>Performance test<br>Error guessing test<br>Field experience test<br><br>**Interface Implementation:**<br>External interfaces test<br>Internal interfaces test<br>Interface consistency check<br>Interaction/communication test<br><br>**Robustness:**<br>Resource usage test<br>Stress test<br>Environmental interference test | `REQUIREMENTS_BASED_TEST`<br>`FAULT_INJECTION_TEST`<br>`BACK_TO_BACK_TEST`<br>`PERFORMANCE_TEST`<br>`ERROR_GUESSING_TEST`<br>`FIELD_EXPERIENCE_TEST`<br>`EXTERNAL_INTERFACE_TEST`<br>`INTERNAL_INTERFACE_TEST`<br>`INTERFACE_CONSISTENCY_CHECK`<br>`INTERACTION_COMMUNICATION_TEST`<br>`RESOURCE_USAGE_TEST`<br>`STRESS_TEST`<br>`ENVIRONMENTAL_INTERFERENCE_TEST` |
| **Vehicle** | Vehicle integration | 4.7.4.3 | **Functional Safety Requirements:**<br>Requirements-based test<br>Fault injection test<br>Long-term test<br>Real-life user test<br><br>**Safety Mechanisms Performance:**<br>Performance test<br>Long-term test<br>Real-life user test<br>Fault injection test<br>Error guessing test<br>Field experience test<br><br>**Interface Implementation:**<br>Internal interfaces test<br>External interfaces test<br>Interaction/communication test<br><br>**Robustness:**<br>Resource usage test<br>Stress test<br>Environmental interference test<br>Long-term test | `REQUIREMENTS_BASED_TEST`<br>`FAULT_INJECTION_TEST`<br>`LONG_TERM_TEST`<br>`REAL_LIFE_USER_TEST`<br>`PERFORMANCE_TEST`<br>`ERROR_GUESSING_TEST`<br>`FIELD_EXPERIENCE_TEST`<br>`INTERNAL_INTERFACE_TEST`<br>`EXTERNAL_INTERFACE_TEST`<br>`INTERACTION_COMMUNICATION_TEST`<br>`RESOURCE_USAGE_TEST`<br>`STRESS_TEST`<br>`ENVIRONMENTAL_INTERFERENCE_TEST` |

## Usage in Plugin

The plugin maps these test methods to specific test levels and verification aspects:

```python
from pytest_iso26262_info import iso26262, SafetyRequirement, AsilLevel, TestLevel, TestMethod

# Unit level testing example
unit_requirement = SafetyRequirement(
    object_id="SSR-001",
    asil=AsilLevel.ASIL_D,
    description="Temperature validation function",
    requirement_level=RequirementLevel.SOFTWARE,
    safety_goal="Prevent thermal damage",
    test_level=TestLevel.UNIT,
    test_method=TestMethod.REQUIREMENTS_BASED_TEST
)

@iso26262([unit_requirement])
def test_temperature_validation_unit():
    # Requirements-based testing at unit level
    pass
```

This ensures that the pytest annotations accurately reflect the ISO 26262 verification approach being used.