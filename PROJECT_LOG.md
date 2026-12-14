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

## 2026-12-07: Initial Python Reconciliation Script

### Work Completed
- Created `scripts/reconcile_workbooks.py` using Python and pandas.
- Established project-relative file paths for the raw and cleaned workbooks.
- Loaded the source worksheets into pandas DataFrames.
- Implemented structural checks for column names, column order, record counts, and missing-value counts.
- Added record identity validation using six identifying fields.
- Investigated the repeated Shipment ID and developed an expanded matching key using Notes to distinguish the two SHP-0013 records.

### Key Results
- Successfully loaded both workbooks.
- Confirmed that both datasets contain 101 records.
- Established initial structural and record identity validation.
- Created the foundation for repeatable programmatic reconciliation.

### Status
The initial Python reconciliation script was operational. Further development was needed to validate documented transformations and compare corresponding records field by field.

### Next Step
Implement transformation checks, record alignment, and field-by-field comparison.

## 2026-12-08: Python Reconciliation Development and Validation

### Work Completed
- Added checks for the six documented Kits Requested numeric conversions.
- Added numeric-type validation for the corresponding cleaned values.
- Implemented record alignment using the expanded matching key.
- Added field-by-field comparison of raw and cleaned records.
- Implemented verification of the documented SHP-0093 trailing-space correction.
- Added record-level missing-value location validation.
- Added detailed reporting of missing-value discrepancies.
- Implemented a nonzero exit status when unexpected differences are found.
- Tested both successful and unsuccessful reconciliation paths.

### Key Results
- All six expected numeric values passed validation.
- The SHP-0093 status correction was verified.
- Missing-value locations matched between aligned datasets.
- Zero unexpected field differences were reported.
- The normal reconciliation run returned PASS.
- The deliberately triggered failure test returned REVIEW REQUIRED.

### Status
The Python reconciliation script now performs structural, identity, transformation, missing-value, and field-level validation. Both normal and failure paths were tested successfully.

### Next Step
Verify the Git checkpoint and continue development with further validation or usability improvements.

## 2026-12-10: Reconciliation Script Hardening and Code Review

### Work Completed
- Added workbook-loading error handling with specific messages for missing files, unreadable Excel workbooks, and unexpected loading errors.
- Tested normal execution and workbook-loading failure scenarios.
- Removed an unused comparison variable.
- Reviewed reconciliation logic across all script sections for redundant operations, unused variables, and assumptions.
- Clarified documentation around the six numeric conversions.
- Added explicit checks confirming the expected SHP-0093 record exists in both workbooks before validating its documented status correction.
- Re-ran the reconciliation successfully.
- Committed script changes while keeping workbook modifications outside the commit.

### Key Results
- Reconciliation completed successfully after the changes.
- Expected record and field comparisons remain intact.
- Error messages provide more useful diagnostic information when expected inputs or records are unavailable.
- No additional changes were recommended for the record identity, matching-key, alignment, or field-comparison logic.

### Status
Script review and targeted improvements completed. Changes committed locally. Workbook files remain outside the commit.

### Next Step
Continue improving project reproducibility with dependency documentation and clear setup and execution instructions for someone cloning the repository.

## 2026-12-14: Project Documentation and Reproducibility

### Work Completed
- Updated README.md with project overview, objectives, methodology, repository structure, dependencies, and setup and execution instructions.
- Reviewed README instructions against the actual workbook paths and worksheet names used by the reconciliation script.
- Updated `.gitignore` to exclude local workbook backup files.
- Created `requirements.txt` with pinned versions of pandas, NumPy, and openpyxl.
- Committed the updated README, `.gitignore`, dependency file, and cleaned workbook.
- Pushed the changes to GitHub.
- Cloned the published repository into a separate test directory.
- Created a fresh Python virtual environment and installed dependencies using `requirements.txt`.
- Executed the reconciliation script successfully from the fresh clone.

### Key Results
- All required project files were present in the GitHub clone.
- All dependencies installed successfully in the fresh environment.
- Reconciliation completed with 101 raw records and 101 cleaned records.
- All structural, identity, transformation, and missing-value checks passed.
- The documented SHP-0093 status correction was verified.
- Zero unexpected field differences were reported.
- Fresh-clone execution returned `RECONCILIATION RESULT: PASS`.

### Status
Project documentation and dependency management completed. The updated repository was successfully published to GitHub and independently tested from a fresh clone. The project can now be set up and executed using the documented instructions.

### Next Step
Conduct a final review of the GitHub repository presentation, including README rendering, documentation links, repository organization, and overall portfolio readiness.