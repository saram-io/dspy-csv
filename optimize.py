"""
DSPy Prompt Optimizer CLI for Life Science Computer System Validation (CSV).
Optimizes DSPy prompts for URS Traceability, GxP Risk, Protocol Verification, and Deviation Analysis.
Sends telemetry traces to local Langfuse instance (http://localhost:3000).
"""

import os
import argparse
import json
import logging
import dspy
from langfuse import observe, Langfuse

from config import get_lm, setup_langfuse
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

logger = logging.getLogger("dspy-csv-optimizer")


def _get_score(eval_res):
    if hasattr(eval_res, "score"):
        return float(eval_res.score)
    return float(eval_res)


@observe(name="dspy_optimize_urs_traceability")
def optimize_urs_traceability(lm, mock: bool = False):
    logger.info("--- Optimizing URS Traceability Module ---")
    trainset = get_urs_traceability_dataset()
    student = URSTraceabilityModule()

    # Evaluate Baseline
    evaluator = dspy.Evaluate(devset=trainset, metric=evaluate_urs_traceability_metric, num_threads=1, display_progress=False)
    baseline_eval = evaluator(student)
    baseline_score = _get_score(baseline_eval)
    logger.info(f"Baseline Score (URS Traceability): {baseline_score:.2f}%")

    if mock:
        logger.info("[Mock Mode] Skipping LLM optimization calls.")
        return student, baseline_score, baseline_score

    optimizer = dspy.BootstrapFewShotWithRandomSearch(
        metric=evaluate_urs_traceability_metric,
        max_bootstrapped_demos=2,
        max_labeled_demos=2,
        num_candidate_programs=3
    )

    compiled_module = optimizer.compile(student, trainset=trainset)
    optimized_eval = evaluator(compiled_module)
    optimized_score = _get_score(optimized_eval)
    logger.info(f"Optimized Score (URS Traceability): {optimized_score:.2f}%")

    return compiled_module, baseline_score, optimized_score


@observe(name="dspy_optimize_gxp_risk")
def optimize_gxp_risk(lm, mock: bool = False):
    logger.info("--- Optimizing GxP Risk Assessment Module ---")
    trainset = get_gxp_risk_dataset()
    student = GxPRiskAssessmentModule()

    evaluator = dspy.Evaluate(devset=trainset, metric=evaluate_gxp_risk_assessment_metric, num_threads=1, display_progress=False)
    baseline_eval = evaluator(student)
    baseline_score = _get_score(baseline_eval)
    logger.info(f"Baseline Score (GxP Risk): {baseline_score:.2f}%")

    if mock:
        logger.info("[Mock Mode] Skipping LLM optimization calls.")
        return student, baseline_score, baseline_score

    optimizer = dspy.BootstrapFewShotWithRandomSearch(
        metric=evaluate_gxp_risk_assessment_metric,
        max_bootstrapped_demos=2,
        max_labeled_demos=2,
        num_candidate_programs=3
    )

    compiled_module = optimizer.compile(student, trainset=trainset)
    optimized_eval = evaluator(compiled_module)
    optimized_score = _get_score(optimized_eval)
    logger.info(f"Optimized Score (GxP Risk): {optimized_score:.2f}%")

    return compiled_module, baseline_score, optimized_score


@observe(name="dspy_optimize_protocol_verification")
def optimize_protocol_verification(lm, mock: bool = False):
    logger.info("--- Optimizing Test Protocol Verification Module ---")
    trainset = get_protocol_verification_dataset()
    student = ProtocolVerificationModule()

    evaluator = dspy.Evaluate(devset=trainset, metric=evaluate_protocol_verification_metric, num_threads=1, display_progress=False)
    baseline_eval = evaluator(student)
    baseline_score = _get_score(baseline_eval)
    logger.info(f"Baseline Score (Protocol Verification): {baseline_score:.2f}%")

    if mock:
        logger.info("[Mock Mode] Skipping LLM optimization calls.")
        return student, baseline_score, baseline_score

    optimizer = dspy.BootstrapFewShot(
        metric=evaluate_protocol_verification_metric,
        max_bootstrapped_demos=2,
        max_labeled_demos=2
    )

    compiled_module = optimizer.compile(student, trainset=trainset)
    optimized_eval = evaluator(compiled_module)
    optimized_score = _get_score(optimized_eval)
    logger.info(f"Optimized Score (Protocol Verification): {optimized_score:.2f}%")

    return compiled_module, baseline_score, optimized_score


@observe(name="dspy_optimize_deviation_analysis")
def optimize_deviation_analysis(lm, mock: bool = False):
    logger.info("--- Optimizing Validation Deviation Analysis Module ---")
    trainset = get_deviation_analysis_dataset()
    student = DeviationAnalysisModule()

    evaluator = dspy.Evaluate(devset=trainset, metric=evaluate_deviation_analysis_metric, num_threads=1, display_progress=False)
    baseline_eval = evaluator(student)
    baseline_score = _get_score(baseline_eval)
    logger.info(f"Baseline Score (Deviation Analysis): {baseline_score:.2f}%")

    if mock:
        logger.info("[Mock Mode] Skipping LLM optimization calls.")
        return student, baseline_score, baseline_score

    optimizer = dspy.BootstrapFewShot(
        metric=evaluate_deviation_analysis_metric,
        max_bootstrapped_demos=2,
        max_labeled_demos=2
    )

    compiled_module = optimizer.compile(student, trainset=trainset)
    optimized_eval = evaluator(compiled_module)
    optimized_score = _get_score(optimized_eval)
    logger.info(f"Optimized Score (Deviation Analysis): {optimized_score:.2f}%")

    return compiled_module, baseline_score, optimized_score


def main():
    parser = argparse.ArgumentParser(description="Run DSPy Prompt Optimization for CSV Use Cases.")
    parser.add_argument("--use-case", type=str, default="all", choices=["urs", "gxp", "protocol", "deviation", "all"], help="Target use case")
    parser.add_argument("--mock", action="store_true", help="Run with mock LLM responses for quick verification without API key")
    parser.add_argument("--save-dir", type=str, default="optimized_prompts", help="Directory to save compiled DSPy modules")
    args = parser.parse_args()

    os.makedirs(args.save_dir, exist_ok=True)
    langfuse_client = setup_langfuse()
    lm = get_lm(mock=args.mock)

    summary_results = {}

    if args.use_case in ["urs", "all"]:
        compiled, base_s, opt_s = optimize_urs_traceability(lm, mock=args.mock)
        summary_results["urs_traceability"] = {"baseline": base_s, "optimized": opt_s}
        compiled.save(os.path.join(args.save_dir, "urs_traceability.json"))

    if args.use_case in ["gxp", "all"]:
        compiled, base_s, opt_s = optimize_gxp_risk(lm, mock=args.mock)
        summary_results["gxp_risk"] = {"baseline": base_s, "optimized": opt_s}
        compiled.save(os.path.join(args.save_dir, "gxp_risk.json"))

    if args.use_case in ["protocol", "all"]:
        compiled, base_s, opt_s = optimize_protocol_verification(lm, mock=args.mock)
        summary_results["protocol_verification"] = {"baseline": base_s, "optimized": opt_s}
        compiled.save(os.path.join(args.save_dir, "protocol_verification.json"))

    if args.use_case in ["deviation", "all"]:
        compiled, base_s, opt_s = optimize_deviation_analysis(lm, mock=args.mock)
        summary_results["deviation_analysis"] = {"baseline": base_s, "optimized": opt_s}
        compiled.save(os.path.join(args.save_dir, "deviation_analysis.json"))

    print("\n=======================================================")
    print("   DSPy CSV PROMPT OPTIMIZER SUMMARY REPORT")
    print("=======================================================")
    print(json.dumps(summary_results, indent=2))
    print(f"\nOptimized programs saved to: {os.path.abspath(args.save_dir)}")
    print("Langfuse Traces sent to local host: http://localhost:3000")


if __name__ == "__main__":
    main()
