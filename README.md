# Student Performance Analysis Using Python & R

A reproducible, one-day research project scaffold for the RabTech Academy
**Data Science with Python & R** internship task.

## Research focus
Among records in the UCI Student Performance dataset, is reporting higher
weekly study time associated with a higher final mathematics grade?

**Important:** This is an observational analysis. It can estimate association,
not prove that increasing study time causes higher grades. The preregistration
in `preregistration.md` is written before outcome analysis. Do not change
hypotheses or analysis decisions after looking at outcome patterns; document
any necessary deviations with a reason and timestamp.

## Dataset
UCI Machine Learning Repository, *Student Performance*:
https://archive.ics.uci.edu/dataset/320/student+performance

Use the mathematics file `student-mat.csv` and its semicolon delimiter.
Download the original file into `data/raw/`. Do not edit the raw file.
The repository does not include student-level raw data.

## Project structure
- `data/raw/` — original downloaded data; never modify
- `data/interim/` — imported/validated intermediate data
- `data/processed/` — analysis-ready data
- `notebooks/` — exploratory/reproducible notebook
- `src/` — reusable Python and R analysis scripts
- `reports/` — preregistration and final report
- `tests/` — synthetic pipeline test (does not use real student outcomes)

## Quick start (Python)
1. Create an environment: `python -m venv .venv`
2. Activate it.
3. Install pinned packages: `pip install -r requirements.txt`
4. Run the synthetic test: `python -m unittest discover -s tests -v`
5. Download `student-mat.csv` from the UCI page into `data/raw/`.
6. Run: `python src/analyze.py`

## R
Install the packages listed in `renv.lock` using `renv` in an R project,
then run `Rscript src/analyze.R`. The R script reads the same raw CSV.

## Evidence for submission
Publish this repository publicly (for example, on GitHub), then submit the
public repository URL in the internship dashboard. Include:
- `preregistration.md`
- Python and R analysis code
- environment files (`requirements.txt`, `renv.lock`)
- passing synthetic test output (capture terminal screenshot or commit CI result)
- final report after running the real-data analysis

Do not submit a local file path as the public proof link. Do not claim the
analysis has run until you have downloaded the dataset and executed it.
