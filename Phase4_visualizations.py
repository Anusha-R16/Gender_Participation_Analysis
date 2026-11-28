"""
Phase 4 — Visualizations
Gender Participation Analysis
Matplotlib + Seaborn charts saved as PNG files
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import numpy as np
import os

# ── Setup ──────────────────────────────────────────────────────────────────────
# Put responses_eda.csv in the same folder as this script
df = pd.read_csv('responses_eda.csv')

OUTPUT_DIR = 'phase4_charts'
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Color palette — consistent across all charts
GENDER_PALETTE = {'Female': '#E07B9A', 'Male': '#5B9BD5', 'Other': '#A78BCA'}
BG_COLOR       = '#F7F4F0'
TITLE_COLOR    = '#1A1A2E'
SUBTITLE_COLOR = '#555566'
GRID_COLOR     = '#E0DDD8'

def style_ax(ax, title, subtitle=''):
    """Apply consistent styling to any axes."""
    ax.set_facecolor(BG_COLOR)
    ax.figure.set_facecolor(BG_COLOR)
    ax.set_title(title, fontsize=14, fontweight='bold', color=TITLE_COLOR,
                 pad=12, loc='left')
    if subtitle:
        ax.set_title(subtitle, fontsize=10, color=SUBTITLE_COLOR,
                     pad=28, loc='left')
    ax.tick_params(colors=SUBTITLE_COLOR, labelsize=9)
    ax.spines[['top', 'right']].set_visible(False)
    ax.spines[['left', 'bottom']].set_color(GRID_COLOR)
    ax.grid(axis='y', color=GRID_COLOR, linewidth=0.7, linestyle='--', zorder=0)
    ax.set_axisbelow(True)

# ── 1. Bar Chart — Activity participation by gender ────────────────────────────
fig, ax = plt.subplots(figsize=(11, 5.5))
fig.patch.set_facecolor(BG_COLOR)

act_gender = (df.groupby(['activity', 'gender'])
                .size()
                .unstack(fill_value=0)
                .reindex(columns=['Female', 'Male', 'Other'], fill_value=0))

x = np.arange(len(act_gender))
w = 0.28
for i, gender in enumerate(['Female', 'Male', 'Other']):
    bars = ax.bar(x + i*w - w, act_gender[gender],
                  width=w, color=GENDER_PALETTE[gender],
                  label=gender, zorder=3, alpha=0.92)
    for bar in bars:
        h = bar.get_height()
        if h > 0:
            ax.text(bar.get_x() + bar.get_width()/2, h + 0.1,
                    str(int(h)), ha='center', va='bottom',
                    fontsize=7.5, color=SUBTITLE_COLOR)

style_ax(ax, 'Activity Participation by Gender',
         'Number of responses per activity, split by gender')
ax.set_xticks(x)
ax.set_xticklabels(act_gender.index, rotation=25, ha='right', fontsize=9)
ax.set_ylabel('Count', color=SUBTITLE_COLOR, fontsize=9)
ax.legend(title='Gender', title_fontsize=9, fontsize=9,
          framealpha=0.5, loc='upper right')
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/1_activity_by_gender_bar.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Chart 1 saved")

# ── 2. Pie Charts — Gender distribution overall + per top dept ─────────────────
fig, axes = plt.subplots(1, 2, figsize=(10, 5))
fig.patch.set_facecolor(BG_COLOR)

# Overall
overall = df.drop_duplicates('usn')['gender'].value_counts()
colors_pie = [GENDER_PALETTE[g] for g in overall.index]
wedges, texts, autotexts = axes[0].pie(
    overall, labels=overall.index, autopct='%1.1f%%',
    colors=colors_pie, startangle=140,
    wedgeprops={'edgecolor': BG_COLOR, 'linewidth': 2},
    textprops={'fontsize': 10, 'color': TITLE_COLOR}
)
for at in autotexts:
    at.set_fontsize(9)
    at.set_color('white')
    at.set_fontweight('bold')
axes[0].set_title('Overall Gender Distribution\n(unique respondents)',
                  fontsize=12, fontweight='bold', color=TITLE_COLOR, pad=10)
axes[0].set_facecolor(BG_COLOR)

# CSE dept only (largest dept)
cse = df[df['dept'] == 'CSE'].drop_duplicates('usn')['gender'].value_counts()
colors_cse = [GENDER_PALETTE[g] for g in cse.index]
wedges2, texts2, autotexts2 = axes[1].pie(
    cse, labels=cse.index, autopct='%1.1f%%',
    colors=colors_cse, startangle=140,
    wedgeprops={'edgecolor': BG_COLOR, 'linewidth': 2},
    textprops={'fontsize': 10, 'color': TITLE_COLOR}
)
for at in autotexts2:
    at.set_fontsize(9)
    at.set_color('white')
    at.set_fontweight('bold')
axes[1].set_title('CSE Department\nGender Distribution',
                  fontsize=12, fontweight='bold', color=TITLE_COLOR, pad=10)
axes[1].set_facecolor(BG_COLOR)

plt.suptitle('Gender Composition of Survey Respondents',
             fontsize=13, color=SUBTITLE_COLOR, y=1.01)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/2_gender_distribution_pie.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Chart 2 saved")

# ── 3. Stacked Bar — Frequency of participation by gender ──────────────────────
fig, ax = plt.subplots(figsize=(8, 5))
fig.patch.set_facecolor(BG_COLOR)

freq_order = ['Regularly', 'Sometimes', 'Rarely', 'Never']
freq_gender = (df.drop_duplicates('usn')
                 .groupby(['gender', 'frequency'])
                 .size()
                 .unstack(fill_value=0))
# keep only existing frequency columns in order
freq_order_present = [f for f in freq_order if f in freq_gender.columns]
freq_gender = freq_gender[freq_order_present]

# Normalize to 100%
freq_pct = freq_gender.div(freq_gender.sum(axis=1), axis=0) * 100

freq_colors = ['#4CAF82', '#FFC857', '#E07B9A', '#B0B0C0']
bottom = pd.Series([0]*len(freq_pct), index=freq_pct.index)
for i, col in enumerate(freq_order_present):
    bars = ax.bar(freq_pct.index, freq_pct[col],
                  bottom=bottom, color=freq_colors[i],
                  label=col, zorder=3, alpha=0.93)
    for bar, bval in zip(bars, bottom):
        h = bar.get_height()
        if h > 4:
            ax.text(bar.get_x() + bar.get_width()/2,
                    bval + h/2,
                    f'{h:.0f}%', ha='center', va='center',
                    fontsize=8.5, color='white', fontweight='bold')
    bottom += freq_pct[col]

style_ax(ax, 'Participation Frequency by Gender',
         'Percentage breakdown of how often students participate')
ax.set_ylabel('Percentage (%)', color=SUBTITLE_COLOR, fontsize=9)
ax.set_ylim(0, 105)
ax.legend(title='Frequency', title_fontsize=9, fontsize=9,
          bbox_to_anchor=(1.01, 1), loc='upper left', framealpha=0.5)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/3_frequency_stacked_bar.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Chart 3 saved")

# ── 4. Heatmap — Activity vs Department (participation count) ──────────────────
fig, ax = plt.subplots(figsize=(10, 5))
fig.patch.set_facecolor(BG_COLOR)

heatmap_data = (df.groupby(['dept', 'activity'])
                  .size()
                  .unstack(fill_value=0))

sns.heatmap(heatmap_data, ax=ax,
            cmap='YlOrRd', annot=True, fmt='d',
            linewidths=0.5, linecolor=BG_COLOR,
            cbar_kws={'label': 'Count', 'shrink': 0.8})

ax.set_title('Activity Participation Heatmap\nby Department',
             fontsize=13, fontweight='bold', color=TITLE_COLOR,
             loc='left', pad=12)
ax.set_xlabel('Activity', fontsize=10, color=SUBTITLE_COLOR)
ax.set_ylabel('Department', fontsize=10, color=SUBTITLE_COLOR)
ax.tick_params(axis='x', rotation=30, labelsize=8.5)
ax.tick_params(axis='y', rotation=0, labelsize=9)
ax.figure.set_facecolor(BG_COLOR)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/4_activity_dept_heatmap.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Chart 4 saved")

# ── 5. Bar Chart — Discouragement rate by gender ──────────────────────────────
fig, ax = plt.subplots(figsize=(7, 5))
fig.patch.set_facecolor(BG_COLOR)

disc_df = df.drop_duplicates('usn').copy()
disc_df['discouraged_yn'] = disc_df['discouraged'].map(
    {'Yes': 1, 'Maybe': 0.5, 'No': 0})

disc_mean = (disc_df.groupby('gender')['discouraged_yn']
               .mean()
               .reindex(['Female', 'Male', 'Other'])
               .dropna() * 100)

colors_bar = [GENDER_PALETTE[g] for g in disc_mean.index]
bars = ax.bar(disc_mean.index, disc_mean.values,
              color=colors_bar, zorder=3, alpha=0.92, width=0.5)
for bar in bars:
    ax.text(bar.get_x() + bar.get_width()/2,
            bar.get_height() + 0.5,
            f'{bar.get_height():.1f}%',
            ha='center', va='bottom',
            fontsize=11, fontweight='bold', color=TITLE_COLOR)

style_ax(ax, 'Discouragement Rate by Gender',
         '"Yes" weighted 100%, "Maybe" 50%, "No" 0%')
ax.set_ylabel('Discouragement Score (%)', color=SUBTITLE_COLOR, fontsize=9)
ax.set_ylim(0, max(disc_mean.values) * 1.3)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/5_discouragement_by_gender.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Chart 5 saved")

# ── 6. Box / Strip — Openness score by gender ─────────────────────────────────
fig, ax = plt.subplots(figsize=(7, 5))
fig.patch.set_facecolor(BG_COLOR)
ax.set_facecolor(BG_COLOR)

open_df = df.drop_duplicates('usn')
palette = {g: GENDER_PALETTE[g] for g in open_df['gender'].unique()}

sns.boxplot(data=open_df, x='gender', y='openness_score',
            palette=palette, ax=ax,
            order=['Female', 'Male', 'Other'],
            linewidth=1.2, fliersize=0,
            boxprops={'alpha': 0.6},
            medianprops={'color': TITLE_COLOR, 'linewidth': 2})
sns.stripplot(data=open_df, x='gender', y='openness_score',
              palette=palette, ax=ax,
              order=['Female', 'Male', 'Other'],
              jitter=True, size=5, alpha=0.7, zorder=5)

style_ax(ax, 'Openness Score Distribution by Gender',
         'Survey Q: "How open are you to trying new activities?" (1–5)')
ax.set_ylabel('Openness Score (1–5)', color=SUBTITLE_COLOR, fontsize=9)
ax.set_xlabel('Gender', color=SUBTITLE_COLOR, fontsize=9)
ax.set_ylim(0.5, 5.5)
plt.tight_layout()
plt.savefig(f'{OUTPUT_DIR}/6_openness_score_boxplot.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ Chart 6 saved")

print(f"\n✅ All 6 charts saved to: {OUTPUT_DIR}")