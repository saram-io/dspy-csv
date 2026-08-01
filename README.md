# DSPy Prompt Optimizer for Computer System Validation (CSV) in Life Sciences

An end-to-end framework built with **DSPy** and **Langfuse** for optimizing LLM prompts in regulated Life Science **Computer System Validation (CSV)** workflows, adhering to GAMP 5 (2nd Edition), FDA 21 CFR Part 11, and EU Annex 11 principles.

## Features

- **LLM Engine**: DeepSeek (`deepseek-v4-flash` via OpenAI-compatible endpoint at `https://api.deepseek.com/v1`).
- **Observability**: Real-time tracing and prompt monitoring with locally hosted **Langfuse** (`http://localhost:3000`).
- **DSPy Prompt Optimizers**: Automated compilation and few-shot instruction tuning using `BootstrapFewShotWithRandomSearch`, `BootstrapFewShot`, and `MIPROv2`.
- **Regulated Domain CSV Use Cases**:
  1. **URS to Functional Traceability & Gap Analysis**: Automated mapping of User Requirement Specifications to Functional Requirements and identification of missing gaps.
  2. **GxP Risk & Part 11 Assessment**: System component GxP impact classification (Direct/Indirect/Non-GxP), 21 CFR Part 11 applicability, initial risk scoring, and mitigation control suggestions.
  3. **Test Protocol Verification & ALCOA+ Data Integrity**: Verification of OQ/PQ test steps, ALCOA+ data integrity compliance, and audit trail test coverage.
  4. **Validation Deviation & CAPA Impact Analysis**: Test execution defect root cause categorization (Software Defect, Environment, Tester Error, Requirement Ambiguity) and GxP validation impact assessment.

---

## Project Structure

```
dspy-csv/
├── config.py                 # DSPy DeepSeek LLM & local Langfuse configuration
├── pyproject.toml            # Dependencies (dspy-ai, langfuse, pydantic, pytest)
├── .env.example              # Environment variables template
├── use_cases/                # DSPy Signatures and Modules
│   ├── urs_traceability.py   # URS to Functional Requirement Traceability
│   ├── gxp_risk_assessment.py# GxP Risk & Part 11 Compliance
│   ├── protocol_verification.py# Test Protocol Verification & ALCOA+
│   └── deviation_analysis.py # Validation Deviation & CAPA Analysis
├── evaluation/               # Metrics and Synthetic Regulated Datasets
│   ├── metrics.py            # Compliance accuracy, precision, and classification metrics
│   └── datasets.py           # Synthetic GxP ground truth datasets
├── optimize.py               # Main DSPy Prompt Optimizer CLI
├── run_demo.py               # Interactive demo runner script
└── tests/
    └── test_modules.py       # Pytest unit tests for all modules and metrics
```

---

## Setup & Quickstart

### 1. Environment Setup

Using `uv` (or standard `venv`):

```bash
uv venv
source .venv/bin/activate
uv pip install -e .
```

### 2. Configure Environment Variables

Copy `.env.example` to `.env` and set your credentials:

```bash
cp .env.example .env
```

Edit `.env`:
```ini
DEEPSEEK_API_KEY=your_deepseek_api_key
DEEPSEEK_API_BASE=https://api.deepseek.com/v1
DEEPSEEK_MODEL=openai/deepseek-v4-flash

LANGFUSE_PUBLIC_KEY=pk-lf-local-csv-validation
LANGFUSE_SECRET_KEY=sk-lf-local-csv-validation
LANGFUSE_HOST=http://localhost:3000
```

---

## Running the Code

### 1. Run Unit Tests
```bash
pytest
```

### 2. Run Interactive Demonstration
To execute the modules with sample GxP validation data and stream traces to Langfuse (`http://localhost:3000`):

```bash
# Run with active API key (or add --mock for offline test)
python run_demo.py --mock
```

### 3. Run DSPy Prompt Optimization
Compile and optimize prompt instructions and few-shot examples using DSPy optimizers:

```bash
# Optimize all CSV use cases
python optimize.py --use-case all --mock

# Optimize a specific use case (e.g. gxp risk assessment)
python optimize.py --use-case gxp
```

Optimized program states will be saved to `optimized_prompts/*.json` for GxP audit trail version control.
