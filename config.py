"""
Configuration module for DSPy LM setup with DeepSeek-v4-flash and Langfuse Observability.
"""

import os
import logging
from typing import Optional
import dspy
from dotenv import load_dotenv
from langfuse import observe, Langfuse

# Load environment variables
load_dotenv()

logger = logging.getLogger("dspy-csv")
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")

# Defaults
DEFAULT_DEEPSEEK_MODEL = os.getenv("DEEPSEEK_MODEL", "openai/deepseek-v4-flash")
DEFAULT_DEEPSEEK_BASE_URL = os.getenv("DEEPSEEK_API_BASE", "https://api.deepseek.com/v1")
DEFAULT_LANGFUSE_HOST = os.getenv("LANGFUSE_HOST", "http://localhost:3000")


def setup_langfuse() -> Optional[Langfuse]:
    """
    Initialize Langfuse client targeting local instance (default http://localhost:3000).
    """
    public_key = os.getenv("LANGFUSE_PUBLIC_KEY", "pk-lf-local-csv-validation")
    secret_key = os.getenv("LANGFUSE_SECRET_KEY", "sk-lf-local-csv-validation")
    host = os.getenv("LANGFUSE_HOST", DEFAULT_LANGFUSE_HOST)

    try:
        langfuse_client = Langfuse(
            public_key=public_key,
            secret_key=secret_key,
            host=host
        )
        logger.info(f"Langfuse observability initialized pointing to {host}")
        return langfuse_client
    except Exception as e:
        logger.warning(f"Failed to initialize Langfuse client: {e}. Observability fallback enabled.")
        return None


def get_lm(api_key: Optional[str] = None, model_name: Optional[str] = None, base_url: Optional[str] = None, mock: bool = False) -> dspy.LM:
    """
    Initialize DSPy LM configured for DeepSeek-v4-flash (OpenAI compatible).
    """
    key = api_key or os.getenv("DEEPSEEK_API_KEY", "")
    model = model_name or os.getenv("DEEPSEEK_MODEL", DEFAULT_DEEPSEEK_MODEL)
    api_base = base_url or os.getenv("DEEPSEEK_API_BASE", DEFAULT_DEEPSEEK_BASE_URL)

    if mock or not key:
        logger.info("Using Dummy/Mock LM for local testing without active API key.")
        # Create a mock LM returning realistic CSV structured JSON for testing
        class CSVValidationMockLM(dspy.LM):
            def __init__(self, model_name="openai/deepseek-v4-flash"):
                super().__init__(model=model_name)
            
            def __call__(self, prompt=None, messages=None, **kwargs):
                import json
                mock_response = {
                    "reasoning": "Mock Chain-of-Thought reasoning for Life Science CSV validation.",
                    "mapped_fr_ids": "FR-101, FR-102",
                    "coverage_status": "FULLY_COVERED",
                    "gap_analysis": "No critical gaps identified in requirement coverage.",
                    "compliance_recommendation": "Proceed to protocol execution.",
                    "gxp_impact": "DIRECT_GXP",
                    "part_11_applicable": "YES",
                    "initial_risk_class": "HIGH",
                    "gamp5_category": "CAT4_CONFIGURED",
                    "recommended_mitigation_controls": "Enforce audit logging and dual authorization.",
                    "verification_status": "ADEQUATE",
                    "alcoa_data_integrity_check": "ALCOA+ principles verified.",
                    "audit_trail_tested": "YES",
                    "test_gaps_identified": "None",
                    "recommendation": "Approve test script for execution.",
                    "root_cause_category": "SOFTWARE_DEFECT",
                    "gxp_validation_impact": "CRITICAL_RETEST_REQUIRED",
                    "technical_justification": "Software defect impacts electronic record integrity.",
                    "capa_action_plan": "Fix software defect and re-execute test protocol."
                }
                return [json.dumps(mock_response, indent=2)]

        lm = CSVValidationMockLM(model_name=model)
    else:
        logger.info(f"Initializing DSPy LM with model: {model} @ {api_base}")
        lm = dspy.LM(
            model=model,
            api_base=api_base,
            api_key=key,
            temperature=0.1
        )

    dspy.configure(lm=lm)
    return lm
