# Project Log

## 2026-10-28: Project Initiation

### Objective
Develop a portfolio project demonstrating Excel-based data quality assessment, cleanup, and validation using a synthetic clinical trial supply dataset.

### Business Context
Clinical supply operations depend on accurate and consistent shipment data. Inconsistent formats, missing values, duplicate records, and implausible quantities can undermine reporting and operational decisions.

### Initial Plan
- Establish a local project and GitHub repository.
- Preserve the raw dataset.
- Profile the data and document potential quality issues.
- Prioritize issues based on operational impact.
- Apply documented cleanup rules.
- Validate the cleaned output.
- Summarize findings and decisions.

### Working Principles
- Preserve the original source data.
- Investigate ambiguous records before changing them.
- Document transformation rules and decisions.
- Validate results after cleanup.
- Keep the project focused and manageable.
- Use synthetic data only.

### Status
Project scope defined, local repository created, synthetic source workbook added, and initial documentation published.

### Next Step
Profile the source data and document data-quality findings before making changes.

## 2026-11-09: Initial Data Profiling

### Work Completed
- Quantified missing Delivery Dates and classified records by Shipment Status.
- Identified six text-formatted Kits Requested values.
- Profiled Shipment Status values using a PivotTable.
- Investigated the singleton Pending status (SHP-0064).
- Investigated the trailing-space Delivered status (SHP-0093).
- Confirmed SHP-0013 is the only repeated Shipment ID.
- Completed a formula-based shipment/delivery chronology check.

### Key Results
- 59 records have missing Delivery Dates.
- 7 of those records are marked Delivered or Delivery Confirmed.
- 6 of 101 Kits Requested values (5.9%) are stored as text.
- 7 distinct Shipment Status labels were identified.
- 1 repeated Shipment ID was identified: SHP-0013.

### Status

Initial profiling checks completed for selected fields. Findings and recommended actions documented in the data quality assessment. Additional profiling may be performed as needed during the cleaning and validation phases.

### Next Step
Define and document transformation rules before creating the cleaned dataset.

## 2026-11-18: Shipment Status Validation

### Work Completed
- Re-examined Shipment Status value discrepancies identified during initial profiling.
- Confirmed one status value contains leading or trailing whitespace using a formula-based check.
- Enumerated distinct Shipment Status values using `UNIQUE`.

### Key Results
- 7 distinct Shipment Status values returned across the 101 records.
- 1 whitespace anomaly confirmed.
- The previously observed eight-value Power Query profile may have included the column header; this explanation remains unverified.

### Status
Shipment Status value enumeration independently confirmed. The previously identified whitespace anomaly was independently verified. The discrepancy between the original Power Query profile and the seven values returned from the data range is provisionally explained but not formally resolved.

### Next Step
Resume project documentation and review outstanding validation tasks without repeating completed checks.

## 2026-12-03: Reconciliation Evidence and Workbook Organization

### Work Completed
- Organized the analysis workbook to retain the Shipment Status Analysis PivotTable separately from the cleaned dataset.
- Added a Reconciliation worksheet to `clinical_supply_cleaned.xlsx`.
- Verified record count (101) and corresponding record order between raw and cleaned worksheets.
- Verified all six Kits Requested text-to-number conversions against the original source values.
- Independently verified the SHP-0093 Shipment Status whitespace correction by comparing raw and cleaned string lengths.

### Key Results
- All six quantity conversions matched their expected values.
- SHP-0093 raw status length: 10 characters.
- SHP-0093 cleaned status length: 9 characters.
- No discrepancies were identified in the specific checks documented above.

### Status
Targeted reconciliation checks completed and documented. Full field-by-field reconciliation of the raw and cleaned datasets remains outstanding.

### Next Step
Evaluate and implement a repeatable programmatic reconciliation process using Python, including record matching, expected transformation handling, and exception reporting.