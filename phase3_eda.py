# ============================================================
#  PHASE 3 — Exploratory Data Analysis (EDA)
#  Gender Participation Analysis in Campus Activities
# ============================================================

import pandas as pd
import numpy as np

df = pd.read_csv("responses_cleaned.csv")

print("="*55)
print("PHASE 3: EDA")
print("="*55)
print(f"Loaded {len(df)} clean responses\n")

# ── 1. Explode multi-select activities into one row per activity ──
df["activities"] = df["activities"].astype(str).str.strip()
df_exp = df.assign(activity=df["activities"].str.split(",")).explode("activity")
df_exp["activity"] = df_exp["activity"].str.strip()

print("Unique activities found:")
print(sorted(df_exp["activity"].unique()))

# ── 2. Overall gender distribution ──
print("\n--- Overall Gender Distribution ---")
print(df["gender"].value_counts())
print(df["gender"].value_counts(normalize=True).mul(100).round(1).astype(str) + "%")

# ── 3. Participation count by gender per activity ──
print("\n--- Activity participation by Gender ---")
act_gender = df_exp.groupby(["activity", "gender"]).size().unstack(fill_value=0)
print(act_gender.to_string())

# ── 4. Participation frequency by gender ──
print("\n--- Frequency of participation by Gender ---")
freq_gender = df.groupby(["gender", "frequency"]).size().unstack(fill_value=0)
print(freq_gender.to_string())

# ── 5. Discouragement by gender ──
print("\n--- Felt discouraged by Gender ---")
disc_gender = df.groupby(["gender", "discouraged"]).size().unstack(fill_value=0)
print(disc_gender.to_string())

# ── 6. Average openness score by gender ──
print("\n--- Avg Openness Score by Gender ---")
print(df.groupby("gender")["openness_score"].mean().round(2))

# ── 7. Avg openness score by department ──
print("\n--- Avg Openness Score by Department ---")
print(df.groupby("dept")["openness_score"].mean().round(2).sort_values())

# ── 8. Participation by year and gender ──
print("\n--- Year vs Gender participation count ---")
print(df.groupby(["year", "gender"]).size().unstack(fill_value=0).to_string())

# ── 9. Most common discouraged activities ──
print("\n--- Discouraged Activities mentioned ---")
disc_acts = df[df["discouraged"] == "Yes"]["discouraged_activity"]
print(disc_acts.value_counts().to_string())

# ── Save exploded version for Phase 4 visualizations ──
df_exp.to_csv("responses_eda.csv", index=False)
print("\nSaved: responses_eda.csv")
print("Next  : run phase4_visualizations.py")