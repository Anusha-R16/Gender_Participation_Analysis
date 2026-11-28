# Gender Participation Analysis in Campus Activities

A data analysis mini project that studies how gender relates to participation in college extracurricular activities. Survey responses are cleaned, explored, visualised, and finally explored through an interactive dashboard.

**DSCE CSE Mini Project 2025-26** · Built with Python, pandas, Matplotlib, Seaborn and Streamlit.

## About the project

Students filled in a Google Form about the activities they take part in, how often they take part, and whether they have ever felt discouraged from joining an activity because of their gender. The project turns those responses into charts and a dashboard that show:

- who participates in which activities
- how often different genders participate
- how many students felt discouraged, and for which activities
- how open students think activities are to every gender

## The survey

The Google Form had 11 questions:

| # | Question | Type |
|---|---|---|
| 1 | Name | Text |
| 2 | USN | Text |
| 3 | Department | Text |
| 4 | Year of study | Choice |
| 5 | Gender | Choice |
| 6 | Activities participated in | Multi-select |
| 7 | How frequently do you participate? | Choice |
| 8 | Have you felt discouraged from joining an activity due to your gender? | Yes / No / Maybe |
| 9 | If yes, which activity? | Optional text |
| 10 | Are activities equally open to every gender? | Scale 1-5 |
| 11 | Any other feedback? | Optional text |

The raw export has **33 responses**. After cleaning, **30 responses** remain.

## Project workflow

The project runs in five phases. Each phase reads the file made by the one before it.

```
Responses1.csv
      |
      v
Phase 2  phase2_cleaning.py         ->  responses_cleaned.csv
      |
      v
Phase 3  phase3_eda.py              ->  responses_eda.csv
      |
      +--> Phase 4  Phase4_visualizations.py  ->  phase4_charts/*.png
      |
      +--> Phase 5  phase5_dashboard.py       ->  interactive Streamlit app
```

### Phase 2: Data cleaning (`phase2_cleaning.py`)

- Renames the long form questions to short column names
- Reports and handles missing values
- Drops rows with missing required fields and removes duplicate USNs
- Standardises gender, department, year, frequency and discouragement labels
- Converts the openness score to a whole number from 1 to 5
- Saves `responses_cleaned.csv`

### Phase 3: Exploratory data analysis (`phase3_eda.py`)

- Splits the multi-select activities column into one row per activity
- Prints summary tables: gender distribution, participation by activity and gender, frequency by gender, discouragement by gender, average openness by gender and by department, year versus gender, and the activities students felt discouraged from
- Saves `responses_eda.csv`

### Phase 4: Visualisations (`Phase4_visualizations.py`)

Saves six charts into the `phase4_charts/` folder:

| File | Chart |
|---|---|
| `1_activity_by_gender_bar.png` | Activity participation by gender (grouped bar) |
| `2_gender_distribution_pie.png` | Gender distribution, overall and for CSE (pie) |
| `3_frequency_stacked_bar.png` | Participation frequency by gender (100% stacked bar) |
| `4_activity_dept_heatmap.png` | Activity by department (heatmap) |
| `5_discouragement_by_gender.png` | Discouragement rate by gender (bar) |
| `6_openness_score_boxplot.png` | Openness score by gender (box and strip plot) |

### Phase 5: Interactive dashboard (`phase5_dashboard.py`)

A Streamlit app with:

- **Sidebar filters** for gender, department, year of study and activity
- **Summary cards** for total students, gender split, average openness score and share who felt discouraged
- **Six charts** that update with the filters: activity participation, frequency, activity-by-department heatmap, gender distribution, discouragement rate and openness score
- An expandable table of the filtered data

## Project structure

```
phase2_cleaning.py          Phase 2: data cleaning
phase3_eda.py               Phase 3: exploratory analysis
Phase4_visualizations.py    Phase 4: static charts
phase5_dashboard.py         Phase 5: Streamlit dashboard
Responses1.csv              Raw survey export (input, kept private)
```

Generated while running: `responses_cleaned.csv`, `responses_eda.csv`, `phase4_charts/`.

## Setup

1. Make sure Python 3.9 or newer is installed.
2. Install the packages:
   ```
   pip install pandas numpy matplotlib seaborn streamlit
   ```
3. Put your survey export in the project folder and name it `Responses1.csv`.

## How to run

Run the phases in order, from the project folder:

```
python phase2_cleaning.py
python phase3_eda.py
python Phase4_visualizations.py
streamlit run phase5_dashboard.py
```

The dashboard opens in your browser, usually at http://localhost:8501.

`phase5_dashboard.py` needs `responses_eda.csv`, so run Phases 2 and 3 first.

## Tech stack

| Area | Used |
|---|---|
| Language | Python 3 |
| Data handling | pandas, NumPy |
| Charts | Matplotlib, Seaborn |
| Dashboard | Streamlit |
| Data collection | Google Forms and Google Sheets |

## Data privacy

The survey records each student's name and USN together with sensitive answers. Do not publish the data files. Keep `Responses1.csv`, `responses_cleaned.csv` and `responses_eda.csv` out of any public repository, for example by adding `*.csv` to `.gitignore`.

## Limitations

- The sample is small (30 usable responses) and comes from one college, so the results show trends in this group and do not prove anything about students in general.
- Results for small groups, such as the "Other" gender category, can change a lot with a single response.
- The data is self-reported, so answers reflect how students see their own experience.

## Authors

Add your names here.
