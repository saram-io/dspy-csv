"""
Pytest unit tests for DSPy Computer System Validation (CSV) modules, signatures, and metrics.
"""

import pytest
import dspy
from config import get_lm
from use_cases import (
    URSTraceabilityModule,
    GxPRiskAssessmentModule,
    ProtocolVerificationModule,
    DeviationAnalysisModule
)
from evaluation import (
    evaluate_urs_traceability_metric,
    evaluate_gxp_risk_assessment_metric,
    evaluate_protocol_verification_metric,
    evaluate_deviation_analysis_metric,
    get_urs_traceability_dataset,
    get_gxp_risk_dataset,
    get_protocol_verification_dataset,
    get_deviation_analysis_dataset
)


@pytest.fixture(autouse=True)
def setup_mock_lm():
    """Setup mock DSPy LM for offline fast pytest execution."""
    get_lm(mock=True)


def test_urs_traceability_module():
    module = URSTraceabilityModule()
    dataset = get_urs_traceability_dataset()
    assert len(dataset) > 0
    
    ex = dataset[0]
    prediction = module(
        urs_id=ex.urs_id,
        urs_description=ex.urs_description,
        functional_requirements=ex.functional_requirements
    )
    assert hasattr(prediction, "mapped_fr_ids")
    assert hasattr(prediction, "coverage_status")


def test_gxp_risk_assessment_module():
    module = GxPRiskAssessmentModule()
    dataset = get_gxp_risk_dataset()
    assert len(dataset) > 0

    ex = dataset[0]
    prediction = module(
        component_id=ex.component_id,
        component_name=ex.component_name,
        functionality_description=ex.functionality_description,
        data_processed=ex.data_processed
    )
    assert hasattr(prediction, "gxp_impact")
    assert hasattr(prediction, "part_11_applicable")
    assert hasattr(prediction, "initial_risk_class")


def test_protocol_verification_module():
    module = ProtocolVerificationModule()
    dataset = get_protocol_verification_dataset()
    assert len(dataset) > 0

    ex = dataset[0]
    prediction = module(
        requirement_id=ex.requirement_id,
        requirement_text=ex.requirement_text,
        test_script_id=ex.test_script_id,
        test_steps=ex.test_steps
    )
    assert hasattr(prediction, "verification_status")
    assert hasattr(prediction, "audit_trail_tested")


def test_deviation_analysis_module():
    module = DeviationAnalysisModule()
    dataset = get_deviation_analysis_dataset()
    assert len(dataset) > 0

    ex = dataset[0]
    prediction = module(
        deviation_id=ex.deviation_id,
        test_protocol_step=ex.test_protocol_step,
        expected_result=ex.expected_result,
        actual_result=ex.actual_result,
        system_log_snippet=ex.system_log_snippet
    )
    assert hasattr(prediction, "root_cause_category")
    assert hasattr(prediction, "gxp_validation_impact")


def test_evaluation_metrics():
    # Mock Example & Prediction objects
    ex_urs = dspy.Example(mapped_fr_ids="FR-102", coverage_status="FULLY_COVERED").with_inputs("mapped_fr_ids", "coverage_status")
    class DummyPred:
        mapped_fr_ids = "FR-102"
        coverage_status = "FULLY_COVERED"
    
    score = evaluate_urs_traceability_metric(ex_urs, DummyPred())
    assert score == 1.0

    ex_gxp = dspy.Example(gxp_impact="DIRECT_GXP", part_11_applicable="YES", initial_risk_class="HIGH")
    class DummyGxPPred:
        gxp_impact = "DIRECT_GXP"
        part_11_applicable = "YES"
        initial_risk_class = "HIGH"

    gxp_score = evaluate_gxp_risk_assessment_metric(ex_gxp, DummyGxPPred())
    assert pytest.approx(gxp_score, 0.01) == 1.0
