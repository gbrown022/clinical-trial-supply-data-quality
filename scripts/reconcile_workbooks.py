
from pathlib import Path
import pandas as pd
import numpy as np


# ============================================================
# 1. PROJECT PATHS AND INPUT FILES
# ============================================================

# Find the project root automatically.
# __file__ means "the location of this Python script."
# .parent.parent moves up from scripts/ to the project folder.
PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_FILE = PROJECT_ROOT / "data" / "raw" / "clinical_supply_raw.xlsx"
CLEANED_FILE = PROJECT_ROOT / "workbook" / "clinical_supply_cleaned.xlsx"


# ============================================================
# 2. LOAD THE WORKBOOK DATA
# ============================================================

# read_excel() loads an Excel worksheet into a pandas DataFrame.
# A DataFrame is essentially a table of rows and columns.

try:

    raw = pd.read_excel(
        RAW_FILE,
        sheet_name="Raw Supply Data"
    )

    # The cleaned worksheet has 14 actual data columns.
    # usecols prevents the two blank trailing Excel columns from loading.
    cleaned = pd.read_excel(
        CLEANED_FILE,
        sheet_name="Cleaned Supply Data",
        usecols=range(14)
    )

except FileNotFoundError as e:
    raise FileNotFoundError(
        f"Required workbook not found: {e.filename}"
    ) from e

except ValueError as e:
    raise ValueError(
        f"Unable to read the Excel workbook: {e}"
    ) from e

except Exception as e:
    raise RuntimeError(
        f"Unexpected error loading workbooks: {e}"
    ) from e

# ============================================================
# 3. BASIC STRUCTURAL VALIDATION
# ============================================================

print("RECONCILIATION SUMMARY")
print("=" * 50)

print(f"Raw records: {len(raw)}")
print(f"Cleaned records: {len(cleaned)}")

# Stop if the two worksheets don't have exactly the same columns
# in exactly the same order. Later comparisons depend on this.
if list(raw.columns) != list(cleaned.columns):
    raise ValueError("Column names or order do not match.")

print("Column names and order: PASS")

# Record counts should agree before we attempt record matching.
if len(raw) != len(cleaned):
    raise ValueError("Record counts do not match.")

print("Record counts: PASS")

# isna() identifies blank/missing cells.
# sum() counts the missing cells in each column.
# equals() checks whether the two sets of counts are identical.
if not raw.isna().sum().equals(cleaned.isna().sum()):
    raise ValueError("Missing-value counts do not match.")

print("Missing-value counts: PASS")


# ============================================================
# 4. VALIDATE RECORD IDENTITIES
# ============================================================

# These six fields describe the identity of a shipment record.
# We use them together because Shipment ID alone is not sufficient:
# two records have missing IDs.
KEY_COLUMNS = [
    "Study ID",
    "Country",
    "Site ID",
    "Site Name",
    "Assigned Depot",
    "Shipment ID",
]

# groupby() groups rows that have identical key values.
# size() counts how many records belong to each group.
# dropna=False ensures records with missing key values are retained.
raw_keys = raw.groupby(
    KEY_COLUMNS,
    dropna=False
).size()

cleaned_keys = cleaned.groupby(
    KEY_COLUMNS,
    dropna=False
).size()

# concat() places the two sets of counts side by side.
# This works much like a full outer join in SQL:
# keys found in either workbook are included.
key_comparison = pd.concat(
    [
        raw_keys.rename("Raw"),
        cleaned_keys.rename("Cleaned")
    ],
    axis=1
).fillna(0)

# Compare the counts for each identity group.
key_comparison["Match"] = (
    key_comparison["Raw"] == key_comparison["Cleaned"]
)

# all() returns True only when every identity group matches.
if not key_comparison["Match"].all():
    print("\nIdentity discrepancies:")
    print(key_comparison[~key_comparison["Match"]])
    raise ValueError("Record identity counts do not match.")

print("Record identity counts: PASS")

# ============================================================
# 5. VALIDATE DOCUMENTED NUMERIC CONVERSIONS
# ============================================================

# These six values were identified as text-formatted in the
# original Excel workbook and converted to numeric values.
# The checks below verify the expected values in both workbooks.
EXPECTED_CONVERSIONS = {
    "SHP-0020": 24,
    "SHP-0070": 24,
    "SHP-0087": 24,
    "SHP-0008": 36,
    "SHP-0053": 12,
    "SHP-0038": 60,
}

# Check that each shipment has the expected value in both workbooks.
for shipment_id, expected_value in EXPECTED_CONVERSIONS.items():

    raw_value = raw.loc[
        raw["Shipment ID"] == shipment_id,
        "Kits Requested"
    ]

    cleaned_value = cleaned.loc[
        cleaned["Shipment ID"] == shipment_id,
        "Kits Requested"
    ]

    # Each shipment ID should identify exactly one record.
    if len(raw_value) != 1 or len(cleaned_value) != 1:
        raise ValueError(
            f"{shipment_id}: expected exactly one record in each workbook."
        )

    # Extract the value from the matching row.
    raw_value = raw_value.iloc[0]
    cleaned_value = cleaned_value.iloc[0]

    # Both workbooks should contain the expected numeric value.
    if raw_value != expected_value:
        raise ValueError(
            f"{shipment_id}: unexpected raw value {raw_value}."
        )

    if cleaned_value != expected_value:
        raise ValueError(
            f"{shipment_id}: unexpected cleaned value {cleaned_value}."
        )

    # Verify that the cleaned value is numeric.
    # bool is excluded because Python treats True and False as integers.

    if not isinstance(cleaned_value, np.number):
        raise ValueError(
            f"{shipment_id}: cleaned value is not numeric."
        )

print("Documented numeric conversions: PASS")


# ============================================================
# 6. VALIDATE THE EXPANDED MATCHING KEY
# ============================================================

# SHP-0013 occurs twice with identical six-field identities.
# Notes distinguishes those two records in this dataset.
# We add Notes to create a unique matching key.
#
# Important: Notes is a practical matching aid here, not a
# universally reliable business identifier.
MATCH_COLUMNS = KEY_COLUMNS + ["Notes"]

# duplicated() marks repeated combinations of the selected fields.
# keep=False marks ALL occurrences of a duplicate, not just later ones.
raw_duplicates = raw.duplicated(
    subset=MATCH_COLUMNS,
    keep=False
)

cleaned_duplicates = cleaned.duplicated(
    subset=MATCH_COLUMNS,
    keep=False
)

# any() asks whether at least one duplicate exists.
# If it does, we stop rather than guessing which records correspond.
if raw_duplicates.any():
    print("\nDuplicate matching keys in raw workbook:")
    print(raw.loc[raw_duplicates, MATCH_COLUMNS].to_string(index=False))
    raise ValueError("Raw matching key is not unique.")

if cleaned_duplicates.any():
    print("\nDuplicate matching keys in cleaned workbook:")
    print(cleaned.loc[cleaned_duplicates, MATCH_COLUMNS].to_string(index=False))
    raise ValueError("Cleaned matching key is not unique.")

print("Expanded matching key uniqueness: PASS")


# ============================================================
# 7. ALIGN THE RECORDS FOR COMPARISON
# ============================================================

# set_index() makes our matching fields the index of each DataFrame.
# This lets pandas identify corresponding records by their key,
# rather than assuming that row 1 matches row 1.
#
# sort_index() puts both DataFrames into the same key order.
raw_indexed = raw.set_index(MATCH_COLUMNS).sort_index()
cleaned_indexed = cleaned.set_index(MATCH_COLUMNS).sort_index()

# We don't need to compare the matching fields again.
# Compare every other column.
COMPARE_COLUMNS = [
    column for column in raw.columns
    if column not in MATCH_COLUMNS
]

raw_compare = raw_indexed[COMPARE_COLUMNS].copy()
cleaned_compare = cleaned_indexed[COMPARE_COLUMNS].copy()

# Verify that missing values occur in the same records
# and columns in both workbooks.
# Compare the locations of missing values.
missing_location_differences = raw_indexed.isna().compare(
    cleaned_indexed.isna()
)

if not missing_location_differences.empty:
    print("\nMissing-value location discrepancies:")
    print(missing_location_differences.to_string())

    raise ValueError(
        "Missing values do not occur in the same records."
    )

print("Missing-value locations: PASS")


# ============================================================
# 8. IDENTIFY THE DOCUMENTED WHITESPACE CORRECTION
# ============================================================

# We expect exactly one documented difference:
# SHP-0093 had a trailing space removed from Shipment Status.
#
# Select that record using its matching-key values.
status_record_key = (
    "STDY-204",
    "CA",
    201.0,
    "Maple Clinical Research",
    "Canada Depot",
    "SHP-0093",
    "Routine resupply",
)

# Confirm the expected record exists in both workbooks.
if status_record_key not in raw_indexed.index:
    raise ValueError(
        "Expected SHP-0093 record not found in raw workbook."
    )

if status_record_key not in cleaned_indexed.index:
    raise ValueError(
        "Expected SHP-0093 record not found in cleaned workbook."
    )

# Extract the original and cleaned status values for that record.
raw_status = raw_indexed.loc[
    status_record_key, "Shipment Status"
]

cleaned_status = cleaned_indexed.loc[
    status_record_key, "Shipment Status"
]

# strip() removes whitespace at the beginning and end of a string.
# We use it here to verify the specific documented correction.
if not (
    isinstance(raw_status, str)
    and isinstance(cleaned_status, str)
    and raw_status.rstrip() == cleaned_status
    and raw_status != cleaned_status
):
    raise ValueError(
        "The documented SHP-0093 whitespace correction "
        "could not be verified."
    )

print("Documented status correction: PASS")
print(f"  Raw:     {raw_status!r}")
print(f"  Cleaned: {cleaned_status!r}")


# ============================================================
# 9. COMPARE VALUES, EXCLUDING ONLY THE VERIFIED CORRECTION
# ============================================================

# Make comparison copies so neither original DataFrame is modified.
raw_normalized = raw_compare.copy()
cleaned_normalized = cleaned_compare.copy()

# Normalize only the specific SHP-0093 value.
# Every other Shipment Status value remains untouched.
raw_normalized.loc[
    status_record_key, "Shipment Status"
] = cleaned_status

# Now compare again.
# Any remaining differences are unexpected and need investigation.
unexpected_differences = raw_normalized.compare(
    cleaned_normalized,
    keep_equal=False
)

print("\nUnexpected field differences:", len(unexpected_differences))

if not unexpected_differences.empty:
    print("\nUNEXPECTED DIFFERENCES:")
    print(unexpected_differences.to_string())


# ============================================================
# 10. FINAL RESULT
# ============================================================

print("\n" + "=" * 50)

if unexpected_differences.empty:
    print("RECONCILIATION RESULT: PASS")
    print("All records and fields agree,")
    print("apart from the verified documented correction.")
else:
    print("RECONCILIATION RESULT: REVIEW REQUIRED")
    print("Unexpected differences were found.")
    raise SystemExit(1)
