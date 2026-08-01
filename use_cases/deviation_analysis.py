"""
DSPy Module for Validation Deviation & Root Cause Analysis in CSV.
Analyzes validation execution failures, categorizes root cause, assesses GxP validation state impact, and outputs CAPA plan.
"""

import dspy


class DeviationAnalysisSignature(dspy.Signature):
    """
    Analyze CSV validation test execution deviations/incidents during IQ/OQ/PQ execution.
    Determine root cause category, evaluate impact on system validation state, and define Corrective Action / Preventive Action (CAPA) steps.
    """
    deviation_id: str = dspy.InputField(desc="Unique deviation tracking ID (e.g., DEV-2026-042)")
    test_protocol_step: str = dspy.InputField(desc="Test protocol step where failure occurred (e.g., Step 4.2 in OQ-VAL-001)")
    expected_result: str = dspy.InputField(desc="Expected behavior specified in approved test script")
    actual_result: str = dspy.InputField(desc="Actual behavior recorded by test engineer")
    system_log_snippet: str = dspy.InputField(desc="Relevant error message or system audit log snippet")

    root_cause_category: str = dspy.OutputField(desc="Category: SOFTWARE_DEFECT, TEST_ENVIRONMENT_ISSUE, TESTER_PROCEDURAL_ERROR, or REQUIREMENT_AMBIGUITY")
    gxp_validation_impact: str = dspy.OutputField(desc="Impact on validated state: CRITICAL_RETEST_REQUIRED, MAJOR_CAPA_NEEDED, or MINOR_NO_IMPACT")
    technical_justification: str = dspy.OutputField(desc="Scientific/technical reasoning supporting impact assessment")
    capa_action_plan: str = dspy.OutputField(desc="Clear step-by-step CAPA plan for remediation and re-testing")


class DeviationAnalysisModule(dspy.Module):
    """
    DSPy Module executing Chain-of-Thought for Deviation Analysis.
    """
    def __init__(self):
        super().__init__()
        self.predictor = dspy.ChainOfThought(DeviationAnalysisSignature)

    def forward(self, deviation_id: str, test_protocol_step: str, expected_result: str, actual_result: str, system_log_snippet: str):
        return self.predictor(
            deviation_id=deviation_id,
            test_protocol_step=test_protocol_step,
            expected_result=expected_result,
            actual_result=actual_result,
            system_log_snippet=system_log_snippet
        )
