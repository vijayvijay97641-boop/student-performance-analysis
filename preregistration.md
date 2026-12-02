# Analysis Preregistration

**Project:** Student Performance Analysis Using Python & R  
**Version:** 1.0  
**Status:** Planned; hypotheses and analysis decisions specified before inspecting outcome patterns.  
**Dataset:** UCI Student Performance, mathematics course (`student-mat.csv`)  
**Registration date:** Fill in the date before downloading/analysing the outcome data.

## 1. Research question
Among students represented in the UCI Student Performance mathematics-course
dataset, is higher reported weekly study time associated with a higher final
mathematics grade (G3)?

## 2. Population and scope
- **Target population:** Students in the secondary-school context represented
  by the UCI Student Performance study in Portugal.
- **Analysis population:** All rows in `student-mat.csv` that meet the
  pre-specified data-validity rules below.
- **Unit of analysis:** One student record.
- **Observation window:** The academic course period represented by the
  dataset; study time is the reported weekly study-time category and G3 is
  the final course grade. This is not a longitudinal follow-up study.

## 3. Exposure, comparator, outcome
- **Exposure:** `studytime`, an ordinal category for weekly study time.
- **Primary comparator:** Higher study time (`studytime` 3 or 4) versus lower
  study time (`studytime` 1 or 2).
- **Primary outcome:** `G3`, final mathematics grade, on the dataset's 0–20 scale.
- **Secondary descriptive measure:** The ordered `studytime` category (1–4).
- **Covariates for adjusted analysis:** `age`, `sex`, `failures`, and `absences`.
  These are selected a priori as plausible student/context characteristics;
  they are not interpreted as a complete causal adjustment set.

## 4. Hypotheses
- **Null hypothesis (H0):** The mean G3 score is equal in the higher- and
  lower-study-time groups in the analysis population.
- **Alternative hypothesis (H1):** The mean G3 score is higher in the
  higher-study-time group than in the lower-study-time group.
- **Primary test:** Two-sided Welch independent-samples t-test at alpha = 0.05.
  The test is two-sided to avoid assuming direction in the test procedure;
  the directional research hypothesis is stated separately.
- **Interpretation:** A statistically significant association does not
  establish causation.

## 5. Eligibility and exclusion rules
Include a row if:
1. it is a student record in `student-mat.csv`;
2. `studytime` is an integer category from 1 through 4; and
3. `G3` is numeric and between 0 and 20 inclusive.

Exclude a row if the primary exposure or outcome is missing or invalid.
For the adjusted model, use complete cases for `G3`, `studytime`, `age`,
`sex`, `failures`, and `absences`; report the adjusted-model sample size.
Do not remove records solely because G3 is zero or because a student has
many absences/failures. Report all exclusions and reasons.

## 6. Data processing and transformations
1. Read the original semicolon-delimited CSV without editing it.
2. Preserve an untouched copy in `data/raw/`.
3. Save a validated copy to `data/interim/`.
4. Create `high_study` = 1 for `studytime` in {3,4}, otherwise 0.
5. Treat `G3` as numeric; do not rescale it.
6. Treat `sex` as a categorical covariate; retain `age`, `failures`,
   and `absences` as numeric.
7. Do not impute missing primary exposure/outcome values.
8. Save the analysis-ready data to `data/processed/`.

## 7. Statistical analysis plan
### Primary analysis
- Report group sample sizes, mean, standard deviation, median, and IQR for G3.
- Estimate the unadjusted mean difference: higher-study group minus
  lower-study group.
- Calculate a 95% confidence interval for the mean difference.
- Conduct a two-sided Welch t-test (alpha = 0.05).
- Report Hedges' g as the standardized effect size.

### Adjusted secondary analysis
Fit ordinary least squares regression:
`G3 ~ high_study + age + sex + failures + absences`.
Report the `high_study` coefficient, 95% confidence interval, p-value,
model sample size, and R-squared. Interpret as an adjusted association.

## 8. Robustness checks
1. Repeat the group comparison using a Mann–Whitney U test.
2. Fit a model using `studytime` as an ordinal numeric predictor (1–4)
   instead of the binary grouping.
3. Compare conclusions with and without records having `absences` above
   the 99th percentile; report the threshold and sample size.
4. Report whether missingness changes the sample size between primary
   and adjusted analyses.

## 9. Reporting and multiplicity
The Welch test is the single primary inferential test. Treat adjusted and
robustness analyses as secondary; report all planned analyses, not only
significant results. Use alpha = 0.05 for the primary test. Report exact
p-values to three significant digits where possible, and confidence intervals
and effect sizes regardless of statistical significance.

## 10. Reproducibility
- Python dependencies are pinned in `requirements.txt`.
- R package versions are recorded in `renv.lock`.
- Python and R scripts implement the same exposure definition and primary
  comparison.
- `tests/test_pipeline.py` tests the pipeline using generated synthetic data.
- Record operating system, Python version, R version, and execution date in
  the final report.
- Never describe synthetic test results as findings about real students.

## 11. Deviations
Any change to the population, variables, exclusions, transformations, tests,
or robustness checks after inspecting outcomes must be documented here with
the date, reason, and whether it was made before or after outcome inspection.

| Date | Deviation | Reason | Before/after outcome inspection |
|---|---|---|---|
| None | None | None | Not applicable |
