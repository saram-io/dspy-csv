"""
DSPy Module for URS to Functional Requirement Traceability & Gap Analysis in CSV.
GAMP 5 2nd Edition compliant traceability matrix synthesis.
"""

import dspy
from typing import List


class URSTraceabilitySignature(dspy.Signature):
    """
    Perform Computer System Validation (CSV) requirement traceability mapping between User Requirement Specification (URS) and Functional Requirements (FR).
    Ensure strict coverage evaluation, identify missing regulatory functional requirements, and output gap analysis.
    """
    urs_id: str = dspy.InputField(desc="Unique identifier of the URS (e.g., URS-LIMS-001)")
    urs_description: str = dspy.InputField(desc="Text description of user requirement for GxP system")
    functional_requirements: str = dspy.InputField(desc="Formatted list or JSON string of system functional requirements (FR-101, FR-102, etc.)")

    mapped_fr_ids: str = dspy.OutputField(desc="Comma-separated list of matching Functional Requirement IDs (e.g., FR-101, FR-103)")
    coverage_status: str = dspy.OutputField(desc="Status: FULLY_COVERED, PARTIALLY_COVERED, or UNCOVERED")
    gap_analysis: str = dspy.OutputField(desc="Detailed technical gap analysis explaining missing functionality or edge cases")
    compliance_recommendation: str = dspy.OutputField(desc="Recommended action for CSV validation team (e.g., draft additional FR, update URS)")


class URSTraceabilityModule(dspy.Module):
    """
    DSPy Module that executes Chain-of-Thought reasoning for URS to FR traceability analysis.
    """
    def __init__(self):
        super().__init__()
        self.predictor = dspy.ChainOfThought(URSTraceabilitySignature)

    def forward(self, urs_id: str, urs_description: str, functional_requirements: str):
        return self.predictor(
            urs_id=urs_id,
            urs_description=urs_description,
            functional_requirements=functional_requirements
        )
