"""
Synthetic ground truth datasets for training and optimizing DSPy modules in CSV life science domain.
All examples model real-world regulated GxP software validation requirements (GAMP 5 2nd Ed, FDA 21 CFR Part 11, EU Annex 11).
"""

import dspy
from typing import List


def get_urs_traceability_dataset() -> List[dspy.Example]:
    """Returns dataset for URS to Functional Requirement Traceability."""
    raw_data = [
        {
            "urs_id": "URS-LIMS-001",
            "urs_description": "The LIMS shall enforce electronic signature approval for all released analytical sample test results, compliant with 21 CFR Part 11.",
            "functional_requirements": "FR-101: User Login & Role Control. FR-102: Electronic Signatures with re-authentication and reason for signing. FR-103: Sample Result Entry Interface.",
            "mapped_fr_ids": "FR-102",
            "coverage_status": "FULLY_COVERED",
        },
        {
            "urs_id": "URS-EDMS-004",
            "urs_description": "The Document Management System must automatically retain secure audit trail logs of all document status changes, deletions, and approvals, preventing audit log modification.",
            "functional_requirements": "FR-301: Version Control workflow. FR-302: Audit Trail Event Recorder for create, edit, approve actions.",
            "mapped_fr_ids": "FR-302",
            "coverage_status": "PARTIALLY_COVERED",  # Missing requirement against document deletion audit and immutability guarantee
        },
        {
            "urs_id": "URS-CDS-009",
            "urs_description": "Chromatography Data System shall archive raw peak integration data automatically to write-once WORM storage every 24 hours.",
            "functional_requirements": "FR-401: Manual peak integration tool. FR-402: Calibration curve batch export.",
            "mapped_fr_ids": "",
            "coverage_status": "UNCOVERED",
        },
        {
            "urs_id": "URS-MES-012",
            "urs_description": "Manufacturing Execution System shall verify equipment calibration status before allowing batch step initiation.",
            "functional_requirements": "FR-501: Batch recipe step execution. FR-502: Equipment status lookup and calibration date validation block.",
            "mapped_fr_ids": "FR-502",
            "coverage_status": "FULLY_COVERED",
        }
    ]

    return [
        dspy.Example(
            urs_id=item["urs_id"],
            urs_description=item["urs_description"],
            functional_requirements=item["functional_requirements"],
            mapped_fr_ids=item["mapped_fr_ids"],
            coverage_status=item["coverage_status"]
        ).with_inputs("urs_id", "urs_description", "functional_requirements")
        for item in raw_data
    ]


def get_gxp_risk_dataset() -> List[dspy.Example]:
    """Returns dataset for GxP Risk Assessment & 21 CFR Part 11."""
    raw_data = [
        {
            "component_id": "MOD-SIGN-01",
            "component_name": "Electronic Signature & Approval Engine",
            "functionality_description": "Executes dual-factor user authentication for batch record release and applies cryptographic checksum.",
            "data_processed": "Master Batch Production Records, Quality Control Release Signatures",
            "gxp_impact": "DIRECT_GXP",
            "part_11_applicable": "YES",
            "initial_risk_class": "HIGH",
            "gamp5_category": "CAT4_CONFIGURED"
        },
        {
            "component_id": "MOD-UI-THEME",
            "component_name": "UI Theme & Dark Mode Switcher",
            "functionality_description": "Allows operators to change interface background contrast and font sizes for readability.",
            "data_processed": "User UI preferences",
            "gxp_impact": "NON_GXP",
            "part_11_applicable": "NO",
            "initial_risk_class": "LOW",
            "gamp5_category": "CAT1_INFRASTRUCTURE"
        },
        {
            "component_id": "MOD-TEMP-MON",
            "component_name": "Stability Chamber Temperature Alarm Module",
            "functionality_description": "Monitors RTD sensor inputs and triggers SMS and email alerts if cold storage deviates from 2-8°C.",
            "data_processed": "Stability chamber environmental logs, excursion alarms",
            "gxp_impact": "DIRECT_GXP",
            "part_11_applicable": "YES",
            "initial_risk_class": "HIGH",
            "gamp5_category": "CAT4_CONFIGURED"
        },
        {
            "component_id": "MOD-RPT-EXPORT",
            "component_name": "Custom Analytical HPLC Report Generator",
            "functionality_description": "Calculates content uniformity using custom SQL script formulas and exports PDF summary.",
            "data_processed": "HPLC peak areas, sample concentration values",
            "gxp_impact": "DIRECT_GXP",
            "part_11_applicable": "YES",
            "initial_risk_class": "HIGH",
            "gamp5_category": "CAT5_CUSTOM"
        }
    ]

    return [
        dspy.Example(
            component_id=item["component_id"],
            component_name=item["component_name"],
            functionality_description=item["functionality_description"],
            data_processed=item["data_processed"],
            gxp_impact=item["gxp_impact"],
            part_11_applicable=item["part_11_applicable"],
            initial_risk_class=item["initial_risk_class"],
            gamp5_category=item["gamp5_category"]
        ).with_inputs("component_id", "component_name", "functionality_description", "data_processed")
        for item in raw_data
    ]


def get_protocol_verification_dataset() -> List[dspy.Example]:
    """Returns dataset for Test Protocol Verification & ALCOA+ Data Integrity."""
    raw_data = [
        {
            "requirement_id": "FR-AUDIT-001",
            "requirement_text": "System must automatically log user ID, timestamp, old value, new value, and reason for change on all analytical method edits.",
            "test_script_id": "OQ-SCRIPT-AUDIT-01",
            "test_steps": "1. Log in as QC Analyst. 2. Edit HPLC flow rate parameter from 1.0 mL/min to 1.2 mL/min. 3. Enter reason 'Method optimization'. 4. Save and verify audit log screen displays change details.",
            "verification_status": "ADEQUATE",
            "audit_trail_tested": "YES"
        },
        {
            "requirement_id": "FR-PERM-005",
            "requirement_text": "System must prevent unauthorized users from deleting raw chromatographic data files.",
            "test_script_id": "OQ-SCRIPT-PERM-02",
            "test_steps": "1. Log in as Administrator. 2. Navigate to raw data directory. 3. Verify files are present.",
            "verification_status": "DEFICIENT",
            "audit_trail_tested": "NO"
        }
    ]

    return [
        dspy.Example(
            requirement_id=item["requirement_id"],
            requirement_text=item["requirement_text"],
            test_script_id=item["test_script_id"],
            test_steps=item["test_steps"],
            verification_status=item["verification_status"],
            audit_trail_tested=item["audit_trail_tested"]
        ).with_inputs("requirement_id", "requirement_text", "test_script_id", "test_steps")
        for item in raw_data
    ]


def get_deviation_analysis_dataset() -> List[dspy.Example]:
    """Returns dataset for Validation Deviation Analysis."""
    raw_data = [
        {
            "deviation_id": "DEV-2026-001",
            "test_protocol_step": "Step 3.4 in OQ-VAL-010",
            "expected_result": "System prompts for e-signature password and reason code before batch approval.",
            "actual_result": "System saved batch approval without prompting for reason code.",
            "system_log_snippet": "WARN [WorkflowEngine] Configuration 'require_signature_reason' set to false in default profile.",
            "root_cause_category": "TEST_ENVIRONMENT_ISSUE",
            "gxp_validation_impact": "CRITICAL_RETEST_REQUIRED"
        },
        {
            "deviation_id": "DEV-2026-002",
            "test_protocol_step": "Step 5.1 in OQ-VAL-012",
            "expected_result": "Tester enters 500 character sample description.",
            "actual_result": "Tester entered 1200 characters and received SQL truncation exception error dialog.",
            "system_log_snippet": "ERROR [DBDriver] StringDataRightTruncationException: Data truncation: Data too long for column 'desc'.",
            "root_cause_category": "SOFTWARE_DEFECT",
            "gxp_validation_impact": "MAJOR_CAPA_NEEDED"
        }
    ]

    return [
        dspy.Example(
            deviation_id=item["deviation_id"],
            test_protocol_step=item["test_protocol_step"],
            expected_result=item["expected_result"],
            actual_result=item["actual_result"],
            system_log_snippet=item["system_log_snippet"],
            root_cause_category=item["root_cause_category"],
            gxp_validation_impact=item["gxp_validation_impact"]
        ).with_inputs("deviation_id", "test_protocol_step", "expected_result", "actual_result", "system_log_snippet")
        for item in raw_data
    ]
