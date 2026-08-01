"""
DSPy Module for GxP Risk Assessment & 21 CFR Part 11 / EU Annex 11 Compliance in CSV.
Evaluates GxP impact, electronic records/signatures applicability, initial risk level, and mitigation controls.
"""

import dspy


class GxPRiskAssessmentSignature(dspy.Signature):
    """
    Perform GxP Risk Assessment for software system components according to GAMP 5 2nd Edition and FDA 21 CFR Part 11 / EU Annex 11.
    Analyze software module functionality and data types to categorize impact, risk level, and required controls.
    """
    component_id: str = dspy.InputField(desc="System component ID (e.g., MOD-AUDIT-01)")
    component_name: str = dspy.InputField(desc="Name of software component/module")
    functionality_description: str = dspy.InputField(desc="Detailed operational description of what the module does")
    data_processed: str = dspy.InputField(desc="Type of data handled (e.g., Patient health data, Batch release records, Raw sensor logs)")

    gxp_impact: str = dspy.OutputField(desc="Classification: DIRECT_GXP, INDIRECT_GXP, or NON_GXP")
    part_11_applicable: str = dspy.OutputField(desc="Applicability of 21 CFR Part 11 / EU Annex 11: YES or NO")
    initial_risk_class: str = dspy.OutputField(desc="Risk Class: HIGH, MEDIUM, or LOW based on patient safety, product quality, and data integrity")
    gamp5_category: str = dspy.OutputField(desc="GAMP 5 Category: CAT1_INFRASTRUCTURE, CAT3_NON_CONFIGURED, CAT4_CONFIGURED, or CAT5_CUSTOM")
    recommended_mitigation_controls: str = dspy.OutputField(desc="Bullet-pointed technical & procedural controls (e.g., Audit trail verification, dual authorization, automated backup verification)")


class GxPRiskAssessmentModule(dspy.Module):
    """
    DSPy Module executing Chain-of-Thought for GxP Risk Assessment.
    """
    def __init__(self):
        super().__init__()
        self.predictor = dspy.ChainOfThought(GxPRiskAssessmentSignature)

    def forward(self, component_id: str, component_name: str, functionality_description: str, data_processed: str):
        return self.predictor(
            component_id=component_id,
            component_name=component_name,
            functionality_description=functionality_description,
            data_processed=data_processed
        )
