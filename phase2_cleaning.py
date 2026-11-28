# ============================================================
#  PHASE 2 — Data Cleaning
#  Gender Participation Analysis in Campus Activities
#  DSCE CSE Mini Project 2025-26
# ============================================================

import pandas as pd
import numpy as np

# ────────────────────────────────────────────────────────────
# STEP 1 — Load raw CSV from Google Sheets
# ────────────────────────────────────────────────────────────
df = pd.read_csv("Responses1.csv")

print("="*55)
print("STEP 1: RAW DATA OVERVIEW")
print("="*55)
print(f"Total responses  : {len(df)}")
print(f"Total columns    : {len(df.columns)}")
print("\nColumn names:")
for i, col in enumerate(df.columns, 1):
    print(f"  {i:>2}. {col}")
print("\nFirst 3 rows:")
print(df.head(3).to_string())


# ────────────────────────────────────────────────────────────
# STEP 2 — Rename columns to short clean names
# ────────────────────────────────────────────────────────────
df.rename(columns={
    "Timestamp"                                                                    : "timestamp",
    "1.What is your name?"                                                         : "name",
    "2.What is your USN?"                                                          : "usn",
    "3.Which deparment?"                                                           : "dept",
    "4.Which year of study?"                                                       : "year",
    "5.What is your Gender?"                                                       : "gender",
    "6.Which activites have you participated in?"                                  : "activities",
    "7.How frequently do you participate?"                                         : "frequency",
    "8.Have you felt discouraged from joining an activity due to your gender?"     : "discouraged",
    "9.If yes, Which activity?"                                                    : "discouraged_activity",
    "10.Are Activites are equally open to every gender?"                           : "openness_score",
    "11.Any other feedback?"                                                       : "feedback",
}, inplace=True)

print("\n" + "="*55)
print("STEP 2: COLUMNS RENAMED")
print("="*55)
print(df.columns.tolist())


# ────────────────────────────────────────────────────────────
# STEP 3 — Inspect missing values BEFORE cleaning
# ────────────────────────────────────────────────────────────
print("\n" + "="*55)
print("STEP 3: MISSING VALUES (before cleaning)")
print("="*55)
missing = df.isnull().sum()
missing_pct = (df.isnull().mean() * 100).round(1)
missing_report = pd.DataFrame({
    "Missing Count" : missing,
    "Missing %"     : missing_pct,
    "Dtype"         : df.dtypes
})
print(missing_report.to_string())


# ────────────────────────────────────────────────────────────
# STEP 4 — Handle missing values
# ────────────────────────────────────────────────────────────
print("\n" + "="*55)
print("STEP 4: HANDLING MISSING VALUES")
print("="*55)

# Q9 — optional question, fill with "Not applicable"
before = df["discouraged_activity"].isnull().sum()
df["discouraged_activity"] = df["discouraged_activity"].fillna("Not applicable")
print(f"discouraged_activity : filled {before} blanks with 'Not applicable'")

# Q11 — optional feedback, fill with empty string
before = df["feedback"].isnull().sum()
df["feedback"] = df["feedback"].fillna("")
print(f"feedback             : filled {before} blanks with empty string")

# Required columns — drop rows where any required field is blank
required_cols = ["name", "usn", "dept", "year", "gender",
                 "activities", "frequency", "discouraged", "openness_score"]
before_drop = len(df)
df.dropna(subset=required_cols, inplace=True)
dropped = before_drop - len(df)
print(f"\nDropped {dropped} rows with missing required fields")
print(f"Remaining rows: {len(df)}")


# ────────────────────────────────────────────────────────────
# STEP 5 — Remove duplicates (same USN submitted twice)
# ────────────────────────────────────────────────────────────
print("\n" + "="*55)
print("STEP 5: REMOVING DUPLICATES")
print("="*55)
before_dup = len(df)
df.drop_duplicates(subset=["usn"], keep="first", inplace=True)
removed_dup = before_dup - len(df)
print(f"Duplicate USNs removed : {removed_dup}")
print(f"Remaining rows         : {len(df)}")


# ────────────────────────────────────────────────────────────
# STEP 6 — Normalize all text columns
# strip spaces + lowercase first, then apply proper labels
# ────────────────────────────────────────────────────────────
print("\n" + "="*55)
print("STEP 6: NORMALIZING TEXT COLUMNS")
print("="*55)

text_cols = ["gender", "dept", "year", "frequency", "discouraged"]
for col in text_cols:
    df[col] = df[col].astype(str).str.strip().str.lower()

print("Stripped whitespace and lowercased:", text_cols)


# ────────────────────────────────────────────────────────────
# STEP 7 — Standardize GENDER labels
# ────────────────────────────────────────────────────────────
print("\n" + "="*55)
print("STEP 7: STANDARDIZING GENDER")
print("="*55)
print("Before:")
print(df["gender"].value_counts().to_string())

df["gender"] = df["gender"].replace({
    "male"                : "Male",
    "female"              : "Female",
    "non-binary / other"  : "Other",
    "prefer not to say"   : "Other",
    "non-binary"          : "Other",
    "other"               : "Other",
})

# catch anything unexpected
valid_genders = ["Male", "Female", "Other"]
df["gender"] = df["gender"].apply(
    lambda x: x if x in valid_genders else "Other"
)

print("\nAfter:")
print(df["gender"].value_counts().to_string())


# ────────────────────────────────────────────────────────────
# STEP 8 — Standardize DEPARTMENT labels
# ────────────────────────────────────────────────────────────
print("\n" + "="*55)
print("STEP 8: STANDARDIZING DEPARTMENT")
print("="*55)
print("Before:")
print(df["dept"].value_counts().to_string())

dept_map = {
    "cse"          : "CSE",
    "ise"          : "ISE",
    "ece"          : "ECE",
    "eee"          : "EEE",
    "me"           : "ME",
    "cv"           : "CV",
    "civil"        : "CV",
    "ai&ml"        : "AI&ML",
    "aiml"         : "AI&ML",
    "ai & ml"      : "AI&ML",
    "ai and ml"    : "AI&ML",
    "mechanical"   : "ME",
    "electronics"  : "ECE",
}
df["dept"] = df["dept"].replace(dept_map)

# anything not mapped → keep as-is but capitalize
known_depts = list(dept_map.values())
df["dept"] = df["dept"].apply(
    lambda x: x if x in known_depts else x.upper()
)

print("\nAfter:")
print(df["dept"].value_counts().to_string())


# ────────────────────────────────────────────────────────────
# STEP 9 — Standardize YEAR labels
# ────────────────────────────────────────────────────────────
print("\n" + "="*55)
print("STEP 9: STANDARDIZING YEAR")
print("="*55)
print("Before:")
print(df["year"].value_counts().to_string())

year_map = {
    "1st year" : "1st Year",
    "1"        : "1st Year",
    "first"    : "1st Year",
    "2nd year" : "2nd Year",
    "2"        : "2nd Year",
    "second"   : "2nd Year",
    "3rd year" : "3rd Year",
    "3"        : "3rd Year",
    "third"    : "3rd Year",
    "4th year" : "4th Year",
    "4"        : "4th Year",
    "fourth"   : "4th Year",
}
df["year"] = df["year"].replace(year_map)

print("\nAfter:")
print(df["year"].value_counts().to_string())


# ────────────────────────────────────────────────────────────
# STEP 10 — Standardize FREQUENCY labels
# ────────────────────────────────────────────────────────────
print("\n" + "="*55)
print("STEP 10: STANDARDIZING FREQUENCY")
print("="*55)

freq_map = {
    "never"                          : "Never",
    "rarely (once a year)"           : "Rarely",
    "rarely"                         : "Rarely",
    "sometimes (a few times a year)" : "Sometimes",
    "sometimes"                      : "Sometimes",
    "regularly (every semester)"     : "Regularly",
    "regularly"                      : "Regularly",
}
df["frequency"] = df["frequency"].replace(freq_map)

print(df["frequency"].value_counts().to_string())


# ────────────────────────────────────────────────────────────
# STEP 11 — Standardize DISCOURAGED labels
# ────────────────────────────────────────────────────────────
print("\n" + "="*55)
print("STEP 11: STANDARDIZING DISCOURAGED")
print("="*55)

disc_map = {
    "yes"              : "Yes",
    "no"               : "No",
    "maybe"            : "Maybe",
    "maybe / not sure" : "Maybe",
    "not sure"         : "Maybe",
}
df["discouraged"] = df["discouraged"].replace(disc_map)

print(df["discouraged"].value_counts().to_string())


# ────────────────────────────────────────────────────────────
# STEP 12 — Fix OPENNESS SCORE to numeric
# Q10 is a 1-5 linear scale — must be int not string
# ────────────────────────────────────────────────────────────
print("\n" + "="*55)
print("STEP 12: FIXING OPENNESS SCORE (1-5)")
print("="*55)

df["openness_score"] = pd.to_numeric(df["openness_score"], errors="coerce")
invalid_scores = df["openness_score"].isnull().sum()
print(f"Invalid / unreadable scores: {invalid_scores}")

# fill any invalid with median
median_score = df["openness_score"].median()
df["openness_score"] = df["openness_score"].fillna(median_score)
df["openness_score"] = df["openness_score"].astype(int)

print(f"Score range: {df['openness_score'].min()} – {df['openness_score'].max()}")
print(df["openness_score"].value_counts().sort_index().to_string())


# ────────────────────────────────────────────────────────────
# STEP 13 — Clean ACTIVITIES column (trim only, don't split yet)
# Splitting/exploding happens in Phase 3 EDA
# ────────────────────────────────────────────────────────────
print("\n" + "="*55)
print("STEP 13: CLEANING ACTIVITIES COLUMN")
print("="*55)

# remove leading/trailing spaces from the whole string
df["activities"] = df["activities"].astype(str).str.strip()

# sample to verify
print("Sample activity values:")
print(df["activities"].head(5).to_string())


# ────────────────────────────────────────────────────────────
# STEP 14 — Final missing value check AFTER cleaning
# ────────────────────────────────────────────────────────────
print("\n" + "="*55)
print("STEP 14: MISSING VALUES (after cleaning)")
print("="*55)
print(df.isnull().sum().to_string())


# ────────────────────────────────────────────────────────────
# STEP 15 — Summary stats of clean dataset
# ────────────────────────────────────────────────────────────
print("\n" + "="*55)
print("STEP 15: CLEAN DATASET SUMMARY")
print("="*55)
print(f"Total clean responses : {len(df)}")
print(f"\nGender breakdown:")
print(df["gender"].value_counts().to_string())
print(f"\nDepartment breakdown:")
print(df["dept"].value_counts().to_string())
print(f"\nYear breakdown:")
print(df["year"].value_counts().to_string())


# ────────────────────────────────────────────────────────────
# STEP 16 — Save cleaned file
# This file is the input for Phase 3 EDA
# ────────────────────────────────────────────────────────────
df.to_csv("responses_cleaned.csv", index=False)

print("\n" + "="*55)
print("PHASE 2 COMPLETE")
print("="*55)
print("Saved: responses_cleaned.csv")
print("Next  : run phase3_eda.py")
print("        (change read_csv to 'responses_cleaned.csv')")