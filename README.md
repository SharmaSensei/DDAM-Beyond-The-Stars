<div align="center">

# ⭐ Beyond the Stars

### Reviewer behaviour, social connections and business reputation on Yelp Philadelphia

*Distributed Data Analysis and Mining · University of Pisa · A.Y. 2026/27 · Group 13*

![PySpark](https://img.shields.io/badge/PySpark-4.3.0-E25A1C?logo=apachespark&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Java](https://img.shields.io/badge/Java-21-007396?logo=openjdk&logoColor=white)
![Data](https://img.shields.io/badge/data-967%2C871_reviews-8A2BE2)
![Notebooks](https://img.shields.io/badge/notebooks-10-success)
![Report](https://img.shields.io/badge/report-LaTeX_·_20_pages-informational)

[📄 **Read the report (PDF)**](report/Group13_BeyondTheStars_report.pdf) &nbsp;·&nbsp; [🧭 Questions](#-the-big-idea) &nbsp;·&nbsp; [📊 Findings](#-what-we-found) &nbsp;· [🚀 Run it](#-how-to-run) &nbsp;·&nbsp; [🧱 Structure](#-repository-structure)

</div>

---

## 💡 The big idea

A Yelp star rating mixes **two things**: how good the place is, and how the person who wrote it *usually* rates.
We measure the person's part with PySpark and follow it through three analytical questions, one supervised and one unsupervised learning task, and one Spark experiment.

> 43% of all ratings are five stars, so star differences are a poor way to compare reviewers.
> We measure generosity by **rank within the same business** instead.

**Dataset:** Yelp Open Dataset, Philadelphia extract: **967,871 reviews · 14,575 businesses · 279,928 users · 845,216 friendships.**

## 🔬 Pipeline

```mermaid
flowchart LR
    R[("Raw Yelp<br/>Parquet")] --> C["02a · 02b · 02c<br/>Cleaning"]
    C --> E["02d<br/>EDA"]
    C --> A1["04a · A1<br/>Reviewer scale"]
    A1 --> A2["04b · A2<br/>Restaurant rankings"]
    A1 --> A3["04c · A3<br/>Friends"]
    A1 --> M1["05 · M1<br/>Negative reviews"]
    A1 --> M2["06 · M2<br/>Reviewer profiles"]
    C --> S1["07 · S1<br/>Spark choices"]
```

## ❓ Research questions

| | Notebook | Question |
|:-:|---|---|
| **A1** | `04a_A1_reviewer_scale` | Do reviewers have a stable personal rating scale once ratings pile up at five stars? Does it change with experience, the Elite badge, or for likely visitors? |
| **A2** | `04b_A2_restaurant_rankings` | How much does a restaurant's rank depend on who rated it and where it is? |
| **A3** | `04c_A3_friends` | Do friends rate the same place more alike than time-matched strangers, and does this fade? |
| **M1** | `05_M1_negative_reviews` | *Supervised.* Using only earlier days, can we flag 1–2 star reviews, and what does the reviewer's history add? |
| **M2** | `06_M2_reviewer_profiles` | *Unsupervised.* Which reviewer profiles exist? K-means vs bisecting K-means; do strict reviewers form a profile? |
| **S1** | `07_S1_spark_choices` | *Optional.* How do our two heaviest Spark workloads scale, and which execution choices change their cost? |

## 📊 What we found

| | Headline result |
|:-:|---|
| **A1** | Reviewers **do** have a stable personal scale (split-half reliability **0.72**). It explains about **12%** of the variation inside a business and does not change with the Elite badge. |
| **A2** | Removing reviewer scales barely moves restaurant rankings (Spearman **0.998**), because lenient and strict reviewers mostly average out. Visitor-heavy areas are not rated higher. |
| **A3** | Friends agree **0.18 stars more** than time-matched strangers at the same place, mostly through shared taste, not a shared scale. |
| **M1** | Without leakage, the reviewer's own history lifts PR-AUC on 2019 from **0.518 to 0.575**. The gain comes from returning reviewers. |
| **M2** | **5 stable reviewer profiles.** Generous reviewers form their own profile; strict reviewers are spread across all of them. |
| **S1** | Join strategy and shuffle partitions matter more for run time than data size. |

**In one sentence:** the average of a popular restaurant is robust to who happened to review it, but one rating says a lot about its author, and a friend's rating of the same place is not an independent opinion.

## 🛠️ Built with

- **PySpark 4.3.0** in local mode (DataFrame API and Spark ML, **no Python UDFs**)
- Parquet checkpoints, grain `assert`s after every join, one fixed *rules cell* per notebook
- pandas, NumPy and Matplotlib only for small aggregates that go to the driver
- LaTeX for the report

## 🚀 How to run

1. Install **Python 3.12**, **Java 21**, then `pip install -r requirements.txt`.
2. Put the course data in `yelp_philadelphia/data/...` (see [Data](#data-not-in-this-repository)).
3. Open the notebooks in the order of the [run table](#run-order) below.

*The notebooks in this repository already contain their outputs, so you can read the full analysis without running anything.*

---

## 🧱 Repository structure

```
.
├── README.md
├── requirements.txt
├── .gitignore                         keeps the data and work/ out of Git
├── setup_spark.py                     Spark session (get_spark), data loading (load_tables), WORK_DIR
├── plot_style.py                      shared figure style
├── 02a_cleaning_businesses.ipynb
├── 02b_cleaning_users_friendships.ipynb
├── 02c_cleaning_reviews.ipynb
├── 02d_eda_checkpoint1.ipynb          exploratory figures (checkpoint 1)
├── 04a_A1_reviewer_scale.ipynb
├── 04b_A2_restaurant_rankings.ipynb
├── 04c_A3_friends.ipynb
├── 05_M1_negative_reviews.ipynb
├── 06_M2_reviewer_profiles.ipynb
├── 07_S1_spark_choices.ipynb
├── figures/                           PNG figures written by the notebooks (aggregates only)
└── report/
    ├── Group13_BeyondTheStars_report.pdf
    └── latex_source/
```

All notebooks stay in the repository root: they import `setup_spark.py` and write `work/` and `figures/` relative to it.

## Data (not in this repository)

The instructor's Yelp Philadelphia package is shared with Yelp's permission for this course only, so it is never committed. Unzip it so that the tables are here:

```
yelp_philadelphia/data/{small,medium,full}/{businesses,reviews,users,friendships}/   (Parquet folders)
```

`load_tables()` checks the row counts of the full tier (14,575 businesses, 967,871 reviews, 279,928 users, 845,216 friendships). Cleaned and derived tables are written to `work/` as Parquet. `yelp_philadelphia/` and `work/` are in `.gitignore`.

## ⚙️ Setup

- Python 3.12, Java 21 (e.g. Eclipse Temurin), `pip install -r requirements.txt`
- Windows only: `winutils.exe` and `hadoop.dll` (Hadoop 3.3.6) in `C:\hadoop\bin`

Every notebook starts the same way, so the Spark settings are identical on every machine (local mode, 6 GB driver, 16 shuffle partitions, UTC session time):

```python
from setup_spark import get_spark, load_tables, WORK_DIR
spark = get_spark("notebook name")
```

## Run order

Run each notebook with **Restart & Run All**, in this order. Final numbers use the full tier.

| # | Notebook | Reads | Writes |
|---|---|---|---|
| 1 | `02a_cleaning_businesses` | businesses, reviews | `work/02a_businesses_v2/` |
| 2 | `02b_cleaning_users_friendships` | users, friendships, reviews | `work/02b_users_friendships_v1/` |
| 3 | `02c_cleaning_reviews` | reviews, businesses, users | `work/02c_reviews_v1/` |
| 4 | `02d_eda_checkpoint1` | reviews, 02b output | figures only |
| 5 | `04a_A1_reviewer_scale` | 02b, 02c | `work/04a_A1_rishi_v1/` (about 13 min) |
| 6 | `04b_A2_restaurant_rankings` | 02a, 02b, 02c, A1 | `work/04b_A2_rishi_v1/` |
| 7 | `04c_A3_friends` | 02a, 02b, 02c, A1 | `work/04c_A3_rishi_v1/` |
| 8 | `05_M1_negative_reviews` | 02a, 02b, 02c, A1 | `work/05_M1_rishi_v1/` |
| 9 | `06_M2_reviewer_profiles` | 02a, 02b, 02c, A1 | `work/06_M2_rishi_v1/` (about 35 min) |
| 10 | `07_S1_spark_choices` | 02b, 02c, raw tiers | `work/07_S1_rishi_v1/` (about 10 min) |

Output folders are written with `mode("errorifexists")`; to rerun a notebook, change `OUTPUT_VERSION` in its rules cell (or delete its own folder in `work/`).

**M1 runs with Java limited to two cores** (so the depth-14 forests fit in the 6 GB driver). Start Jupyter from a terminal with:

```
# Windows PowerShell
$env:JAVA_TOOL_OPTIONS = '-XX:ActiveProcessorCount=2'
# macOS / Linux
export JAVA_TOOL_OPTIONS='-XX:ActiveProcessorCount=2'
```

The first cell of M1 must print "cores used by Spark: 2". Start Jupyter again **without** this setting for S1, which measures run times with all cores.

## 📐 Conventions

- Every notebook has one rules cell: all thresholds, grids and decision rules are fixed there before any result.
- Original columns are never overwritten; data problems become `dq_*` flags and safe repairs get their own `*_clean` column. Nothing is imputed when the correct value cannot be reconstructed.
- `source_*` columns and votes are Yelp 2022 snapshot values and are never used as model features. Time logic uses `review_date`.
- Built-in Spark functions only (no Python UDFs), aggregate before joining, broadcast small tables, an `assert` on the grain after every join, Parquet checkpoints read back from disk. Only small aggregates go to the driver for plots.
- Every table and figure is followed by a "We found that…" sentence; each analysis notebook ends with an answer and a limitations cell.

## 🔒 Data rules

Course use only: do not share, re-upload or forward the data. Any public use of results needs approval first (Yelp review). The data is deleted when the course is over.

---

<div align="center">

**Group 13** · Rishi Shravan Sharma · Mohd Tarik Mohd Farook Shaikh · Mohammad Ismail
Instructor: Prof. Valentina Pansanella · University of Pisa, SoBigData Master

</div>
