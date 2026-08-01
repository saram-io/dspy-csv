"""
Interactive Demonstration Script for Life Science CSV DSPy Modules.
Runs baseline/optimized DSPy modules against real-world GxP validation scenarios.
"""

import argparse
import json
import logging
from langfuse import observe, Langfuse

from config import get_lm, setup_langfuse
from use_cases import (
    URSTraceabilityModule,
    GxPRiskAssessmentModule,
    ProtocolVerificationModule,
    DeviationAnalysisModule
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("run_demo")


@observe(name="demo_urs_traceability")
def run_urs_demo(mock: bool = False):
    print("\n-------------------------------------------------------------")
    print(" USE CASE 1: URS to Functional Traceability & Gap Analysis")
    print("-------------------------------------------------------------")
    module = URSTraceabilityModule()
    
    urs_id = "URS-LIMS-2026-08"
    urs_desc = (
        "The LIMS system shall automatically track and enforce dual-user authorization (Peer Reviewer and QA Approver) "
        "before any batch release certificate of analysis (CoA) can be digitally signed and finalized."
    )
    frs = (
        "FR-101: Single user e-signature for sample result entry. "
        "FR-102: CoA PDF file generator module."
    )

    print(f"[Input URS]: {urs_id}")
    print(f"[Description]: {urs_desc}")
    print(f"[Available FRs]: {frs}")

    res = module(urs_id=urs_id, urs_description=urs_desc, functional_requirements=frs)
    
    print("\n[DSPy Prediction Result]:")
    print(f"  Mapped FR IDs: {getattr(res, 'mapped_fr_ids', 'N/A')}")
    print(f"  Coverage Status: {getattr(res, 'coverage_status', 'N/A')}")
    print(f"  Gap Analysis: {getattr(res, 'gap_analysis', 'N/A')}")
    print(f"  Compliance Rec: {getattr(res, 'compliance_recommendation', 'N/A')}")
    return res


@observe(name="demo_gxp_risk_assessment")
def run_gxp_risk_demo(mock: bool = False):
    print("\n-------------------------------------------------------------")
    print(" USE CASE 2: GxP Risk Assessment & 21 CFR Part 11 Evaluation")
    print("-------------------------------------------------------------")
    module = GxPRiskAssessmentModule()

    comp_id = "MOD-AUDIT-EVAL"
    comp_name = "Audit Log Search & Electronic Signature Verifier"
    comp_desc = "Provides real-time inspection of database table mutations and verifies SHA-256 digital signature validity."
    data_type = "Batch release decision records, user authentication timestamps, audit logs"

    print(f"[Input Component]: {comp_id} - {comp_name}")
    print(f"[Functionality]: {comp_desc}")
    print(f"[Data Processed]: {data_type}")

    res = module(
        component_id=comp_id,
        component_name=comp_name,
        functionality_description=comp_desc,
        data_processed=data_type
    )

    print("\n[DSPy Prediction Result]:")
    print(f"  GxP Impact: {getattr(res, 'gxp_impact', 'N/A')}")
    print(f"  Part 11 Applicable: {getattr(res, 'part_11_applicable', 'N/A')}")
    print(f"  Initial Risk Class: {getattr(res, 'initial_risk_class', 'N/A')}")
    print(f"  GAMP 5 Category: {getattr(res, 'gamp5_category', 'N/A')}")
    print(f"  Mitigation Controls: {getattr(res, 'recommended_mitigation_controls', 'N/A')}")
    return res


@observe(name="demo_protocol_verification")
def run_protocol_demo(mock: bool = False):
    print("\n-------------------------------------------------------------")
    print(" USE CASE 3: Test Protocol Verification & Data Integrity (ALCOA+)")
    print("-------------------------------------------------------------")
    module = ProtocolVerificationModule()

    req_id = "FR-AUDIT-088"
    req_text = "System must maintain immutable audit trail of all sample weight entries and prevent deletion of scale calibration records."
    test_id = "OQ-SCRIPT-SCALE-01"
    steps = (
        "Step 1: Log in as Lab Analyst. Step 2: Record balance calibration weight of 10.000g. "
        "Step 3: Edit recorded weight value to 10.002g. Step 4: Verify screen displays 10.002g."
    )

    print(f"[Requirement]: {req_id} - {req_text}")
    print(f"[Test Script]: {test_id}")
    print(f"[Test Steps]: {steps}")

    res = module(
        requirement_id=req_id,
        requirement_text=req_text,
        test_script_id=test_id,
        test_steps=steps
    )

    print("\n[DSPy Prediction Result]:")
    print(f"  Verification Status: {getattr(res, 'verification_status', 'N/A')}")
    print(f"  ALCOA+ Check: {getattr(res, 'alcoa_data_integrity_check', 'N/A')}")
    print(f"  Audit Trail Tested: {getattr(res, 'audit_trail_tested', 'N/A')}")
    print(f"  Test Gaps: {getattr(res, 'test_gaps_identified', 'N/A')}")
    print(f"  Recommendation: {getattr(res, 'recommendation', 'N/A')}")
    return res


@observe(name="demo_deviation_analysis")
def run_deviation_demo(mock: bool = False):
    print("\n-------------------------------------------------------------")
    print(" USE CASE 4: Validation Deviation & Root Cause / CAPA Impact Analysis")
    print("-------------------------------------------------------------")
    module = DeviationAnalysisModule()

    dev_id = "DEV-2026-VAL-099"
    step = "Step 6.2 in OQ-VAL-200 (Batch Release Execution)"
    expected = "System requires QA Manager password entry and 2FA token code."
    actual = "System accepted password but bypassed 2FA token entry requirement."
    logs = "WARN [SecurityFilter] 2FA validation module unreachable on port 8443; fallback to basic auth active."

    print(f"[Deviation ID]: {dev_id} @ {step}")
    print(f"[Expected]: {expected}")
    print(f"[Actual]: {actual}")
    print(f"[Log Snippet]: {logs}")

    res = module(
        deviation_id=dev_id,
        test_protocol_step=step,
        expected_result=expected,
        actual_result=actual,
        system_log_snippet=logs
    )

    print("\n[DSPy Prediction Result]:")
    print(f"  Root Cause Category: {getattr(res, 'root_cause_category', 'N/A')}")
    print(f"  GxP Validation Impact: {getattr(res, 'gxp_validation_impact', 'N/A')}")
    print(f"  Technical Justification: {getattr(res, 'technical_justification', 'N/A')}")
    print(f"  CAPA Action Plan: {getattr(res, 'capa_action_plan', 'N/A')}")
    return res


def main():
    parser = argparse.ArgumentParser(description="Run CSV DSPy Interactive Demo.")
    parser.add_argument("--mock", action="store_true", help="Run with mock LLM for local quick testing")
    args = parser.parse_args()

    setup_langfuse()
    get_lm(mock=args.mock)

    print("==================================================================")
    print("   LIFE SCIENCE COMPUTER SYSTEM VALIDATION (CSV) DSPY DEMO")
    print("   LLM: DeepSeek-v4-flash | Base URL: https://api.deepseek.com/v1")
    print("   Observability: Langfuse @ http://localhost:3000")
    print("==================================================================")

    run_urs_demo(mock=args.mock)
    run_gxp_risk_demo(mock=args.mock)
    run_protocol_demo(mock=args.mock)
    run_deviation_demo(mock=args.mock)

    print("\n==================================================================")
    print(" Demo complete! Traces logged to Langfuse at http://localhost:3000")
    print("==================================================================")


if __name__ == "__main__":
    main()
