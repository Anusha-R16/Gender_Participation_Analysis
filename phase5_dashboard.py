"""
Phase 5 — Interactive Dashboard (Streamlit)
Gender Participation Analysis
Run with: streamlit run phase5_dashboard.py
Place responses_eda.csv in the same folder.
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import numpy as np

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Gender Participation Analysis",
    page_icon="📊",
    layout="wide"
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    /* Main background */
    .stApp { background-color: #F7F4F0; }

    /* Sidebar */
    [data-testid="stSidebar"] { background-color: #1A1A2E; }
    [data-testid="stSidebar"] * { color: #E0DDD8 !important; }
    [data-testid="stSidebar"] .stMultiSelect span { background-color: #3C3466 !important; }

    /* Cards */
    .metric-card {
        background: white;
        border-radius: 12px;
        padding: 20px 24px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.07);
        border-left: 4px solid #E07B9A;
        margin-bottom: 8px;
    }
    .metric-card.blue  { border-left-color: #5B9BD5; }
    .metric-card.green { border-left-color: #4CAF82; }
    .metric-card.purple{ border-left-color: #A78BCA; }

    .metric-label { font-size: 12px; color: #888; text-transform: uppercase;
                    letter-spacing: 0.05em; margin-bottom: 4px; }
    .metric-value { font-size: 28px; font-weight: 700; color: #1A1A2E; }
    .metric-sub   { font-size: 12px; color: #aaa; margin-top: 2px; }

    /* Section headers */
    .section-title {
        font-size: 15px; font-weight: 700; color: #1A1A2E;
        border-bottom: 2px solid #E07B9A;
        padding-bottom: 6px; margin-bottom: 16px;
    }

    /* Chart containers */
    .chart-box {
        background: white; border-radius: 12px; padding: 20px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.07); margin-bottom: 16px;
    }

    h1 { color: #1A1A2E !important; }
    .stMarkdown p { color: #555566; }
</style>
""", unsafe_allow_html=True)

# ── Constants ──────────────────────────────────────────────────────────────────
GENDER_PALETTE = {'Female': '#E07B9A', 'Male': '#5B9BD5', 'Other': '#A78BCA'}
BG   = '#F7F4F0'
GRID = '#E8E5E0'
FREQ_ORDER = ['Regularly', 'always', 'Sometimes', 'Rarely', 'Never']
FREQ_COLORS = ['#4CAF82', '#68C99A', '#FFC857', '#E07B9A', '#B0B0C0']

def style_ax(ax, title='', subtitle=''):
    ax.set_facecolor('white')
    ax.figure.set_facecolor('white')
    if title:
        ax.set_title(title, fontsize=12, fontweight='bold', color='#1A1A2E',
                     pad=10, loc='left')
    if subtitle:
        ax.annotate(subtitle, xy=(0, 1.04), xycoords='axes fraction',
                    fontsize=9, color='#888')
    ax.tick_params(colors='#888', labelsize=9)
    ax.spines[['top', 'right']].set_visible(False)
    ax.spines[['left', 'bottom']].set_color(GRID)
    ax.grid(axis='y', color=GRID, linewidth=0.7, linestyle='--', zorder=0)
    ax.set_axisbelow(True)

# ── Load data ──────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv('responses_eda.csv')
    return df

try:
    df_raw = load_data()
except FileNotFoundError:
    st.error("⚠️ `responses_eda.csv` not found. Place it in the same folder as this script.")
    st.stop()

# ── Sidebar filters ────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🔍 Filters")
    st.markdown("---")

    all_genders = sorted(df_raw['gender'].dropna().unique())
    sel_gender = st.multiselect("Gender", all_genders, default=all_genders)

    all_depts = sorted(df_raw['dept'].dropna().unique())
    sel_dept = st.multiselect("Department", all_depts, default=all_depts)

    all_years = sorted(df_raw['year'].dropna().unique())
    sel_year = st.multiselect("Year of Study", all_years, default=all_years)

    all_activities = sorted(df_raw['activity'].dropna().unique())
    sel_activity = st.multiselect("Activity", all_activities, default=all_activities)

    st.markdown("---")
    st.markdown("**Phase 5 — Interactive Dashboard**")
    st.markdown("Gender Participation Analysis Project")

# ── Apply filters ──────────────────────────────────────────────────────────────
df = df_raw[
    df_raw['gender'].isin(sel_gender) &
    df_raw['dept'].isin(sel_dept) &
    df_raw['year'].isin(sel_year) &
    df_raw['activity'].isin(sel_activity)
].copy()

df_unique = df.drop_duplicates('usn')   # one row per student for student-level metrics

# ── Header ─────────────────────────────────────────────────────────────────────
st.title("📊 Gender Participation Analysis")
st.markdown("Explore how gender influences extracurricular participation across departments and activities.")

if df.empty:
    st.warning("No data matches the selected filters. Please adjust the sidebar.")
    st.stop()

# ── KPI Cards ──────────────────────────────────────────────────────────────────
total_students  = df_unique['usn'].nunique()
total_responses = len(df)
female_pct      = (df_unique['gender'] == 'Female').mean() * 100
male_pct        = (df_unique['gender'] == 'Male').mean() * 100
avg_openness    = df_unique['openness_score'].mean()
discouraged_pct = (df_unique['discouraged'] == 'Yes').mean() * 100

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f"""<div class="metric-card">
        <div class="metric-label">Total Students</div>
        <div class="metric-value">{total_students}</div>
        <div class="metric-sub">{total_responses} activity entries</div>
    </div>""", unsafe_allow_html=True)
with c2:
    st.markdown(f"""<div class="metric-card blue">
        <div class="metric-label">Gender Split</div>
        <div class="metric-value">{female_pct:.0f}% / {male_pct:.0f}%</div>
        <div class="metric-sub">Female / Male</div>
    </div>""", unsafe_allow_html=True)
with c3:
    st.markdown(f"""<div class="metric-card green">
        <div class="metric-label">Avg Openness Score</div>
        <div class="metric-value">{avg_openness:.1f} / 5</div>
        <div class="metric-sub">Willingness to try new activities</div>
    </div>""", unsafe_allow_html=True)
with c4:
    st.markdown(f"""<div class="metric-card purple">
        <div class="metric-label">Felt Discouraged</div>
        <div class="metric-value">{discouraged_pct:.0f}%</div>
        <div class="metric-sub">Answered "Yes" to discouragement</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Row 1: Activity by Gender + Frequency Stacked Bar ─────────────────────────
col1, col2 = st.columns([3, 2])

with col1:
    st.markdown('<div class="section-title">Activity Participation by Gender</div>', unsafe_allow_html=True)
    fig, ax = plt.subplots(figsize=(8, 4))

    act_gender = (df.groupby(['activity', 'gender'])
                    .size()
                    .unstack(fill_value=0))
    for g in ['Female', 'Male', 'Other']:
        if g not in act_gender.columns:
            act_gender[g] = 0
    act_gender = act_gender[['Female', 'Male', 'Other']]

    x = np.arange(len(act_gender))
    w = 0.26
    for i, gender in enumerate(['Female', 'Male', 'Other']):
        bars = ax.bar(x + i*w - w, act_gender[gender],
                      width=w, color=GENDER_PALETTE[gender],
                      label=gender, zorder=3, alpha=0.9)
        for bar in bars:
            h = bar.get_height()
            if h > 0:
                ax.text(bar.get_x() + bar.get_width()/2, h + 0.05,
                        str(int(h)), ha='center', va='bottom',
                        fontsize=7, color='#555')

    style_ax(ax)
    ax.set_xticks(x)
    ax.set_xticklabels(act_gender.index, rotation=28, ha='right', fontsize=8.5)
    ax.set_ylabel('Count', fontsize=9, color='#888')
    ax.legend(title='Gender', fontsize=8, title_fontsize=8,
              framealpha=0.4, loc='upper right')
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col2:
    st.markdown('<div class="section-title">Participation Frequency by Gender</div>', unsafe_allow_html=True)
    fig, ax = plt.subplots(figsize=(5, 4))

    freq_present = [f for f in FREQ_ORDER if f in df_unique['frequency'].values]
    freq_gender  = (df_unique.groupby(['gender', 'frequency'])
                              .size()
                              .unstack(fill_value=0))
    freq_gender  = freq_gender.reindex(columns=freq_present, fill_value=0)
    freq_pct     = freq_gender.div(freq_gender.sum(axis=1), axis=0) * 100

    bottom = pd.Series([0.0]*len(freq_pct), index=freq_pct.index)
    for i, col in enumerate(freq_present):
        bars = ax.bar(freq_pct.index, freq_pct[col],
                      bottom=bottom, color=FREQ_COLORS[i % len(FREQ_COLORS)],
                      label=col, zorder=3, alpha=0.9)
        for bar, bval in zip(bars, bottom):
            h = bar.get_height()
            if h > 6:
                ax.text(bar.get_x() + bar.get_width()/2,
                        bval + h/2, f'{h:.0f}%',
                        ha='center', va='center',
                        fontsize=8, color='white', fontweight='bold')
        bottom += freq_pct[col]

    style_ax(ax)
    ax.set_ylabel('%', fontsize=9, color='#888')
    ax.set_ylim(0, 110)
    ax.legend(title='Frequency', fontsize=7.5, title_fontsize=8,
              bbox_to_anchor=(1.01, 1), loc='upper left', framealpha=0.4)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

# ── Row 2: Heatmap + Pie ───────────────────────────────────────────────────────
col3, col4 = st.columns([3, 2])

with col3:
    st.markdown('<div class="section-title">Activity × Department Heatmap</div>', unsafe_allow_html=True)
    fig, ax = plt.subplots(figsize=(8, 3.8))

    hm = (df.groupby(['dept', 'activity']).size().unstack(fill_value=0))
    sns.heatmap(hm, ax=ax, cmap='YlOrRd', annot=True, fmt='d',
                linewidths=0.5, linecolor='#F7F4F0',
                cbar_kws={'label': 'Count', 'shrink': 0.8})
    ax.set_xlabel('Activity', fontsize=9, color='#888')
    ax.set_ylabel('Department', fontsize=9, color='#888')
    ax.tick_params(axis='x', rotation=30, labelsize=8)
    ax.tick_params(axis='y', rotation=0, labelsize=8.5)
    ax.figure.set_facecolor('white')
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col4:
    st.markdown('<div class="section-title">Gender Distribution</div>', unsafe_allow_html=True)
    fig, ax = plt.subplots(figsize=(4.5, 3.8))

    gender_counts = df_unique['gender'].value_counts()
    colors_pie    = [GENDER_PALETTE.get(g, '#ccc') for g in gender_counts.index]
    wedges, texts, autotexts = ax.pie(
        gender_counts, labels=gender_counts.index,
        autopct='%1.1f%%', colors=colors_pie, startangle=140,
        wedgeprops={'edgecolor': 'white', 'linewidth': 2},
        textprops={'fontsize': 10, 'color': '#1A1A2E'}
    )
    for at in autotexts:
        at.set_fontsize(9)
        at.set_color('white')
        at.set_fontweight('bold')
    ax.figure.set_facecolor('white')
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

# ── Row 3: Discouragement + Openness ──────────────────────────────────────────
col5, col6 = st.columns(2)

with col5:
    st.markdown('<div class="section-title">Discouragement Rate by Gender</div>', unsafe_allow_html=True)
    fig, ax = plt.subplots(figsize=(5, 3.5))

    disc = df_unique.copy()
    disc['score'] = disc['discouraged'].map({'Yes': 1, 'Maybe': 0.5, 'No': 0})
    disc_mean = disc.groupby('gender')['score'].mean() * 100
    disc_mean = disc_mean.reindex(['Female', 'Male', 'Other']).dropna()

    bars = ax.bar(disc_mean.index, disc_mean.values,
                  color=[GENDER_PALETTE.get(g, '#ccc') for g in disc_mean.index],
                  width=0.45, zorder=3, alpha=0.9)
    for bar in bars:
        ax.text(bar.get_x() + bar.get_width()/2,
                bar.get_height() + 0.5,
                f'{bar.get_height():.1f}%',
                ha='center', va='bottom',
                fontsize=11, fontweight='bold', color='#1A1A2E')

    style_ax(ax, subtitle='"Yes"=100%, "Maybe"=50%, "No"=0%')
    ax.set_ylabel('Discouragement Score (%)', fontsize=9, color='#888')
    if not disc_mean.empty:
        ax.set_ylim(0, max(disc_mean.values) * 1.35)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

with col6:
    st.markdown('<div class="section-title">Openness Score by Gender</div>', unsafe_allow_html=True)
    fig, ax = plt.subplots(figsize=(5, 3.5))

    palette = {g: GENDER_PALETTE.get(g, '#ccc') for g in df_unique['gender'].unique()}
    order   = [g for g in ['Female', 'Male', 'Other'] if g in df_unique['gender'].values]

    sns.boxplot(data=df_unique, x='gender', y='openness_score',
                hue='gender', palette=palette, ax=ax, order=order,
                linewidth=1.2, fliersize=0,
                boxprops={'alpha': 0.6},
                medianprops={'color': '#1A1A2E', 'linewidth': 2},
                legend=False)
    sns.stripplot(data=df_unique, x='gender', y='openness_score',
                  hue='gender', palette=palette, ax=ax, order=order,
                  jitter=True, size=5, alpha=0.7, zorder=5, legend=False)

    style_ax(ax, subtitle='Survey Q: How open are you to trying new activities? (1–5)')
    ax.set_ylabel('Openness Score (1–5)', fontsize=9, color='#888')
    ax.set_xlabel('Gender', fontsize=9, color='#888')
    ax.set_ylim(0.5, 5.5)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()

# ── Raw data table ─────────────────────────────────────────────────────────────
st.markdown("---")
with st.expander("📋 View Filtered Raw Data"):
    display_cols = ['name', 'usn', 'dept', 'year', 'gender',
                    'activity', 'frequency', 'discouraged', 'openness_score']
    st.dataframe(df[display_cols].reset_index(drop=True), use_container_width=True)
    st.caption(f"{len(df)} rows shown after filters applied.")

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<center style='color:#aaa; font-size:12px;'>"
    "Phase 5 — Gender Participation Analysis Dashboard · Built with Streamlit"
    "</center>",
    unsafe_allow_html=True
)