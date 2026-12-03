# Natural Language Workflow Generator

A Python and Streamlit project that turns process descriptions into ordered, readable workflow steps using deterministic text parsing and domain-specific rules. It is a rule-based automation prototype, not a trained language model or a workflow execution engine.

[Streamlit demo (availability may vary)](https://ai-workflow-generator-cysztisfr9rbs8ro7fcuuw.streamlit.app/) · [CI checks](https://github.com/Ganeshbasani/ai-workflow-generator/actions)

<img alt="Workflow generator interface" src="https://github.com/user-attachments/assets/834efbf3-e2db-4db9-a3d2-56cad13f90e3" width="90%" />

## Features

- Convert natural-language process descriptions into ordered steps
- Domain-specific rules for business, education, software, IT infrastructure, real estate and healthcare examples
- Optional PDF or TXT context uploads
- Deduplication and step numbering
- CSV and PDF export
- Regression tests for validation, payment handling, duplicate steps and fallback behavior

## Processing pipeline

```mermaid
flowchart LR
    A[Process description] --> B[Normalize and split sentences]
    B --> C[Keyword and rule matching]
    C --> D[Deduplicate and number]
    D --> E[Review workflow]
    E --> F[Export CSV or PDF]
```

### Example

Input: **Customer registers, places order, makes payment and generates invoice.**

Example generated steps:

1. Register new client/customer
2. Process order request
3. Process payment transaction
4. Generate tax invoice

## Stack

Python · Streamlit · Regular expressions · pandas · pypdf · fpdf2 · unittest · GitHub Actions

## Run locally

```bash
git clone https://github.com/Ganeshbasani/ai-workflow-generator.git
cd ai-workflow-generator
python -m venv .venv
# Activate your virtual environment.
python -m pip install -r requirements.txt
streamlit run app.py
```

Run regression tests:

```bash
python -m unittest discover -s tests -v
```

## Repository layout

- [Streamlit UI and export utilities](app.py)
- [Deterministic workflow rules](workflow.py)
- [Dependencies](requirements.txt)
- [Regression tests](tests/test_workflow.py)
- [Continuous integration](.github/workflows/ci.yml)

## Limitations

Output quality depends on keyword coverage and input wording. Steps are suggestions for human review, not executed actions; the system does not validate domain-specific regulatory, medical or operational requirements. It does not claim arbitrary natural-language understanding or enterprise-scale benchmarks.

[Ganesh Basani — engineering portfolio](https://github.com/Ganeshbasani)
