# Clinical Trial Supply Data Quality

## Overview

This project demonstrates a structured approach to assessing, cleaning, and validating synthetic clinical trial supply shipment data.

The project uses Excel for data profiling and cleaning, documented data-quality rules to support transformation decisions, and Python/pandas to reconcile the original and cleaned workbooks.

The broader objective is to demonstrate how imperfect operational data can be investigated, organized, and validated to produce more reliable information for reporting and decision-making.

## Objectives

- Identify missing, inconsistent, and potentially anomalous data.
- Investigate data-quality issues before making changes.
- Apply documented and traceable data-cleaning rules.
- Validate the cleaned dataset against the original.
- Use Python to automate reconciliation checks.
- Communicate findings, assumptions, and limitations clearly.

## Dataset

The project uses a synthetic clinical trial supply dataset representing shipment records.

The data contains deliberately introduced quality issues, including:

- Missing values.
- Inconsistent text formats.
- Numeric values stored as text.
- Potentially anomalous quantities.
- Potential duplicate records.
- Missing shipment and delivery information.

No real clinical trial, patient, or sponsor data is used.

The original dataset is preserved as the source of truth. Cleaning decisions and validation results are documented separately.

## Data Quality Findings

The assessment identified several categories of data-quality concerns:

- Missing site identifiers and delivery dates.
- Missing delivery dates associated with some shipments marked as delivered.
- Inconsistent shipment status formatting.
- Numeric values stored as text.
- Missing shipped quantities.
- Negative or unusually large shipment quantities.
- Potential duplicate shipment records.
- Missing shipment identifiers within individual studies.

Not every anomaly represents a confirmed error. Unusual values are identified for investigation rather than automatically corrected.

See `documentation/data_quality_assessment.md` for the detailed assessment and `documentation/cleaning_rules.md` for documented transformation decisions.

## Methodology

The project follows a documented workflow:

1. Profile the original dataset.
2. Identify and investigate data-quality issues.
3. Document findings and proposed corrections.
4. Apply justified cleaning rules.
5. Validate the cleaned workbook.
6. Reconcile the original and cleaned workbooks using Python.
7. Document results and limitations.

Excel was used for initial profiling, investigation, and cleaning. Python/pandas was introduced to provide repeatable, programmatic validation.

## Reconciliation and Validation

The reconciliation script is located at:

`scripts/reconcile_workbooks.py`

It compares the original and cleaned workbooks and checks:

- Column names and order.
- Record counts.
- Missing-value counts and locations.
- Record identity counts.
- Documented numeric conversions.
- Expanded matching-key uniqueness.
- Documented shipment-status correction.
- Unexpected field-level differences.

The script recognizes a documented correction to the shipment status for SHP-0093, where trailing whitespace was removed from the value `Delivered `.

The successful reconciliation reports:

- 101 raw records.
- 101 cleaned records.
- Zero unexpected field differences.
- All documented validation checks passing.

A successful reconciliation indicates agreement between the source and cleaned workbooks, apart from the documented correction. It does not establish that every underlying business value is accurate or complete.

## Tools and Technologies

- Microsoft Excel
- Python 3.15.2
- pandas
- NumPy
- openpyxl
- Git and GitHub
- Visual Studio Code
- PowerShell

## Repository Structure

```text
clinical-trial-supply-data-quality/
│
├── data/
│   └── raw/
│       └── clinical_supply_raw.xlsx
│
├── documentation/
│   ├── cleaning_rules.md
│   └── data_quality_assessment.md
│
├── scripts/
│   └── reconcile_workbooks.py
│
├── workbook/
│   ├── clinical_supply_analysis.xlsx
│   └── clinical_supply_cleaned.xlsx
│
├── requirements.txt
├── PROJECT_LOG.md
├── README.md
└── .gitignore
```

## Setup and Execution

### Prerequisites

- Python 3.15.2
- Git
- Access to the project repository

### Create a virtual environment

From the project root:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### Run reconciliation

```powershell
python .\scripts\reconcile_workbooks.py
```

The script reports a reconciliation result of `PASS` when all expected checks succeed.

If unexpected differences or validation failures are detected, the script reports `REVIEW REQUIRED` and exits with a nonzero status.

The script expects the original and cleaned workbooks at their configured repository paths.

## Limitations

- The dataset is synthetic and intended for demonstration purposes.
- Findings are limited to the supplied dataset and documented validation rules.
- Potential anomalies are not automatically treated as confirmed errors.
- Reconciliation verifies consistency between workbooks, not the accuracy of the underlying business information.
- The project demonstrates a focused data-quality and reconciliation workflow, not a complete clinical trial supply management system.

## Project Status

The initial data assessment, cleaning documentation, workbook validation, and Python reconciliation development are complete.

Current work focuses on reproducibility, documentation, and final repository review.