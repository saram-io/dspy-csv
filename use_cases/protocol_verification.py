"""
DSPy Module for Test Protocol Verification & Data Integrity (ALCOA+) Checks in CSV.
Evaluates test step adequacy, audit trail inclusion, and expected outcome verification.
"""

import dspy


class ProtocolVerificationSignature(dspy.Signature):
    """
    Verify software test scripts/protocols against GxP requirements and ALCOA+ Data Integrity principles (Attributable, Legible, Contemporaneous, Original, Accurate).
    Identify test gaps, audit trail coverage, and verification status.
    """
    requirement_id: str = dspy.InputField(desc="Requirement ID being tested (e.g., FR-LIMS-202)")
    requirement_text: str = dspy.InputField(desc="Full text of functional requirement")
    test_script_id: str = dspy.InputField(desc="Test script identifier (e.g., OQ-SCRIPT-04)")
    test_steps: str = dspy.InputField(desc="Sequential test procedure steps executed during validation")

    verification_status: str = dspy.OutputField(desc="Status: ADEQUATE, INSUFFICIENT, or DEFICIENT")
    alcoa_data_integrity_check: str = dspy.OutputField(desc="Assessment of ALCOA+ compliance (e.g., Contemporaneous timestamp logging, user ID capture)")
    audit_trail_tested: str = dspy.OutputField(desc="Audit Trail Verification Covered: YES or NO")
    test_gaps_identified: str = dspy.OutputField(desc="Specific gaps in step procedure or missing boundary test cases")
    recommendation: str = dspy.OutputField(desc="Actionable update to test protocol before execution")


class ProtocolVerificationModule(dspy.Module):
    """
    DSPy Module executing Chain-of-Thought for Test Protocol Verification.
    """
    def __init__(self):
        super().__init__()
        self.predictor = dspy.ChainOfThought(ProtocolVerificationSignature)

    def forward(self, requirement_id: str, requirement_text: str, test_script_id: str, test_steps: str):
        return self.predictor(
            requirement_id=requirement_id,
            requirement_text=requirement_text,
            test_script_id=test_script_id,
            test_steps=test_steps
        )
