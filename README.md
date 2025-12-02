# pytest-iso26262-info

A pytest plugin for embedding ISO26262 safety object information into JUnit XML reports.

## Overview

This plugin allows you to annotate your test cases with ISO26262 safety requirement information and automatically embeds that information into JUnit XML reports. This is essential for traceability in safety-critical software development following the ISO26262 standard.

## Installation

```bash
pip install pytest-iso26262-info
```

## Quick Start

```python
from pytest_iso26262_info import iso26262, SafetyRequirement, AsilLevel, RequirementLevel

# Define a safety requirement
requirement = SafetyRequirement(
    object_id="REQ-MIN-001",
    asil=AsilLevel.ASIL_B,
    description="Minimal showcase safety requirement", 
    requirement_level=RequirementLevel.FUNCTIONAL,
    safety_goal="Demonstrate FR-VS-009 and FR-VS-011 capabilities"
)

# Annotate your test
@iso26262([requirement])
def test_edge_case_boundaries():
    assert True
```

## XML Output

The plugin generates JUnit XML with embedded ISO26262 information:

```xml
<testcase classname="test_module" name="test_edge_case_boundaries">
    <iso26262>
        <safety-object 
            id="REQ-MIN-001" 
            asil="asil_b" 
            type="requirement" 
            test-method="requirement_based_testing" 
            test-level="system" 
            requirement-level="functional" 
            safety-goal="Demonstrate FR-VS-009 and FR-VS-011 capabilities" />
    </iso26262>
</testcase>
```

## Development Status

This plugin is in active development. Currently supports:
- ✅ Safety requirements with ASIL levels
- 🚧 Test level and method specification
- 🚧 Multiple safety objects per test
- ❌ Safety interfaces (planned)
- ❌ Safety mechanisms (planned)