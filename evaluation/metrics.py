"""
Domain-specific metrics for Life Science Computer System Validation (CSV) DSPy module evaluation.
Metrics calculate compliance accuracy, structural fidelity, and categorical match score.
"""

import dspy
import re


def _normalize(val: str) -> str:
    """Helper to clean and normalize output strings for soft string matching."""
    if not val:
        return ""
    return re.sub(r'[^A-Za-z0-9_]', '', str(val).upper())


def evaluate_urs_traceability_metric(example: dspy.Example, pred, trace=None) -> float:
    """
    Evaluates URS Traceability predictions.
    Scores based on:
    1. Coverage status match (0.5 weight)
    2. Detection of correct Functional Requirement IDs (0.5 weight)
    """
    score = 0.0
    
    # Check coverage status match
    expected_status = _normalize(getattr(example, "coverage_status", ""))
    pred_status = _normalize(getattr(pred, "coverage_status", ""))
    
    if expected_status and expected_status in pred_status:
        score += 0.5
    elif expected_status == pred_status:
        score += 0.5

    # Check mapped FR IDs
    expected_frs = set(re.findall(r'FR-[A-Za-z0-9-]+', getattr(example, "mapped_fr_ids", "")))
    pred_frs = set(re.findall(r'FR-[A-Za-z0-9-]+', getattr(pred, "mapped_fr_ids", "")))

    if expected_frs:
        if expected_frs == pred_frs:
            score += 0.5
        elif expected_frs.intersection(pred_frs):
            intersection_ratio = len(expected_frs.intersection(pred_frs)) / len(expected_frs)
            score += 0.5 * intersection_ratio
    else:
        # If no FRs expected (UNCOVERED) and none predicted
        if not pred_frs:
            score += 0.5

    return score


def evaluate_gxp_risk_assessment_metric(example: dspy.Example, pred, trace=None) -> float:
    """
    Evaluates GxP Risk Assessment predictions.
    Scores based on:
    1. GxP impact match (DIRECT_GXP, INDIRECT_GXP, NON_GXP) - 0.4 weight
    2. 21 CFR Part 11 applicability match (YES/NO) - 0.3 weight
    3. Initial Risk class match (HIGH/MEDIUM/LOW) - 0.3 weight
    """
    score = 0.0

    exp_gxp = _normalize(getattr(example, "gxp_impact", ""))
    pred_gxp = _normalize(getattr(pred, "gxp_impact", ""))
    if exp_gxp and exp_gxp in pred_gxp:
        score += 0.4

    exp_p11 = _normalize(getattr(example, "part_11_applicable", ""))
    pred_p11 = _normalize(getattr(pred, "part_11_applicable", ""))
    if exp_p11 and exp_p11 in pred_p11:
        score += 0.3

    exp_risk = _normalize(getattr(example, "initial_risk_class", ""))
    pred_risk = _normalize(getattr(pred, "initial_risk_class", ""))
    if exp_risk and exp_risk in pred_risk:
        score += 0.3

    return score


def evaluate_protocol_verification_metric(example: dspy.Example, pred, trace=None) -> float:
    """
    Evaluates Test Protocol Verification predictions.
    Scores based on:
    1. Verification status match (ADEQUATE/INSUFFICIENT/DEFICIENT) - 0.5 weight
    2. Audit trail coverage match (YES/NO) - 0.5 weight
    """
    score = 0.0

    exp_status = _normalize(getattr(example, "verification_status", ""))
    pred_status = _normalize(getattr(pred, "verification_status", ""))
    if exp_status and exp_status in pred_status:
        score += 0.5

    exp_audit = _normalize(getattr(example, "audit_trail_tested", ""))
    pred_audit = _normalize(getattr(pred, "audit_trail_tested", ""))
    if exp_audit and exp_audit in pred_audit:
        score += 0.5

    return score


def evaluate_deviation_analysis_metric(example: dspy.Example, pred, trace=None) -> float:
    """
    Evaluates Validation Deviation Analysis predictions.
    Scores based on:
    1. Root Cause Category match - 0.5 weight
    2. GxP Validation Impact match - 0.5 weight
    """
    score = 0.0

    exp_root = _normalize(getattr(example, "root_cause_category", ""))
    pred_root = _normalize(getattr(pred, "root_cause_category", ""))
    if exp_root and exp_root in pred_root:
        score += 0.5

    exp_impact = _normalize(getattr(example, "gxp_validation_impact", ""))
    pred_impact = _normalize(getattr(pred, "gxp_validation_impact", ""))
    if exp_impact and exp_impact in pred_impact:
        score += 0.5

    return score
