# Student Performance Analysis Using Python & R

A data analysis project completed as part of the RabTech Academy Data Science with Python & R internship.

## Research Question

Among students in the UCI Student Performance Mathematics dataset, is higher reported weekly study time associated with a higher final mathematics grade?

## Dataset

- Source: UCI Machine Learning Repository
- Dataset: Student Performance
- File: `student-mat.csv`
- Total observations: 395
- Outcome variable: `G3` (final mathematics grade)
- Study time variable: `studytime`

The original dataset is stored locally in `data/raw/` and is not included in this repository.

## Tools and Technologies

- Python
- R
- Pandas
- NumPy
- SciPy
- Statsmodels
- RStudio
- Git and GitHub

## Project Structure

```text
student-performance-analysis/
│
├── data/
│   ├── raw/
│   ├── interim/
│   └── processed/
│
├── src/
│   ├── analyze.py
│   └── analyze.R
│
├── reports/
│   ├── analysis_results.csv
│   ├── analysis_summary.txt
│   └── R_analysis_summary.txt
│
├── preregistration.md
├── requirements.txt
├── renv.lock
└── README.md
```

## Analysis Methods

The project includes:

1. Data validation and cleaning
2. Descriptive statistics
3. Welch independent samples t-test
4. Mean difference and 95% confidence interval
5. Hedges' g effect size
6. Adjusted linear regression
7. Mann–Whitney U test
8. Ordinal study-time regression
9. Robustness analysis excluding extreme absence values
10. Python and R results comparison

## Key Results

| Measure | Result |
|---|---:|
| Total students | 395 |
| High study-time group | 92 |
| Low study-time group | 303 |
| High study-time mean grade | 11.36 |
| Low study-time mean grade | 10.13 |
| Mean difference | 1.23 |
| Welch t-test p-value | 0.03067 |
| Hedges' g | 0.269 |
| Adjusted regression coefficient | 1.286 |
| Adjusted regression p-value | 0.01416 |
| Mann–Whitney p-value | 0.006047 |

### Interpretation

Students reporting higher weekly study time had an average final mathematics grade approximately 1.23 points higher than students reporting lower study time.

The Welch t-test and adjusted regression showed statistically significant associations at the 0.05 significance level.

The effect size was small.

The Python and R analyses produced consistent results.

**Important limitation:** This is an observational study. The results show an association and do not establish that increased study time causes higher mathematics grades.

## How to Run the Python Analysis

1. Install Python.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Download `student-mat.csv` from the UCI dataset page.
4. Place the file inside `data/raw/`.
5. Run:

```bash
python src/analyze.py
```

## How to Run the R Analysis

1. Install R and RStudio.
2. Open the project directory.
3. Run the R script:

```r
source("src/analyze.R")
```

## Output Files

The analysis generates:

- `data/interim/student_performance_validated.csv`
- `data/processed/student_performance.csv`
- `reports/analysis_results.csv`
- `reports/analysis_summary.txt`
- `reports/R_analysis_summary.txt`

## Research Documentation

The analysis plan and research decisions are documented in `preregistration.md`. The timing of the analysis and documentation should be interpreted transparently; this document should not be represented as a prospective preregistration if outcomes were already inspected.

## Conclusion

The analysis found a positive association between reported weekly study time and final mathematics grades.

Both Python and R implementations produced consistent findings, demonstrating a reproducible data analysis workflow.

## Author

RabTech Academy Internship Project

**Project:** Student Performance Analysis Using Python & R
