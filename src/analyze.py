
"""
Student Performance Analysis
RabTech Academy Internship - Task 02

Research question:
Do students with attendance >= 75% have higher
average exam scores than students with attendance < 75%?

This script performs a Welch's t-test, calculates
Cohen's d, confidence intervals, and saves results.
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats


# Project directories
ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def load_data(file_path):
    """Load and validate student performance data."""

    df = pd.read_csv(file_path)

    required_columns = ["attendance_pct", "exam_score"]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(
                f"Missing required column: {column}"
            )

    df = df[required_columns].copy()

    df["attendance_pct"] = pd.to_numeric(
        df["attendance_pct"], errors="coerce"
    )

    df["exam_score"] = pd.to_numeric(
        df["exam_score"], errors="coerce"
    )

    # Exclusion rules
    df = df.dropna()
    df = df[
        df["attendance_pct"].between(0, 100)
        & df["exam_score"].between(0, 100)
    ]

    if len(df) < 4:
        raise ValueError("At least 4 valid records are required.")

    return df


def analyze(df):
    """Perform preregistered statistical analysis."""

    high = df.loc[
        df["attendance_pct"] >= 75, "exam_score"
    ]

    low = df.loc[
        df["attendance_pct"] < 75, "exam_score"
    ]

    if len(high) < 2 or len(low) < 2:
        raise ValueError(
            "Each attendance group needs at least 2 students."
        )

    # Descriptive statistics
    high_mean = high.mean()
    low_mean = low.mean()

    difference = high_mean - low_mean

    # Welch's independent samples t-test
    test = stats.ttest_ind(
        high, low, equal_var=False
    )

    # Standard error and confidence interval
    se = np.sqrt(
        high.var(ddof=1) / len(high)
        + low.var(ddof=1) / len(low)
    )

    df_welch = (
        (high.var(ddof=1) / len(high)
         + low.var(ddof=1) / len(low)) ** 2
        /
        (
            (high.var(ddof=1) / len(high)) ** 2
            / (len(high) - 1)
            +
            (low.var(ddof=1) / len(low)) ** 2
            / (len(low) - 1)
        )
    )

    critical = stats.t.ppf(0.975, df_welch)

    ci_low = difference - critical * se
    ci_high = difference + critical * se

    # Cohen's d effect size
    pooled_sd = np.sqrt(
        (
            (len(high) - 1) * high.var(ddof=1)
            +
            (len(low) - 1) * low.var(ddof=1)
        )
        / (len(high) + len(low) - 2)
    )

    cohens_d = difference / pooled_sd

    results = {
        "high_attendance_n": len(high),
        "low_attendance_n": len(low),
        "high_attendance_mean": high_mean,
        "low_attendance_mean": low_mean,
        "mean_difference": difference,
        "confidence_interval_95_low": ci_low,
        "confidence_interval_95_high": ci_high,
        "welch_t_statistic": test.statistic,
        "p_value": test.pvalue,
        "cohens_d": cohens_d,
    }

    return results


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--input",
        default=str(DATA_DIR / "processed"
                    / "student_performance.csv"),
        help="Path to processed student CSV"
    )

    args = parser.parse_args()

    df = load_data(args.input)

    results = analyze(df)

    # Save results
    result_df = pd.DataFrame(
        [results]
    )

    output_file = OUTPUT_DIR / "analysis_results.csv"

    result_df.to_csv(output_file, index=False)

    # Save readable report
    report_file = OUTPUT_DIR / "analysis_summary.txt"

    with open(report_file, "w", encoding="utf-8") as f:
        f.write("STUDENT PERFORMANCE ANALYSIS\n")
        f.write("============================\n\n")

        for key, value in results.items():
            f.write(f"{key}: {value:.4f}\n")

        f.write("\nInterpretation:\n")

        if results["p_value"] < 0.05:
            f.write(
                "A statistically significant difference "
                "was observed between the groups.\n"
            )
        else:
            f.write(
                "No statistically significant difference "
                "was detected between the groups.\n"
            )

        f.write(
            "\nThis observational comparison does not "
            "establish causation.\n"
        )

    print("Analysis completed successfully!")
    print(result_df.to_string(index=False))
    print(f"\nResults saved to: {output_file}")
    print(f"Report saved to: {report_file}")


if __name__ == "__main__":
    main()
  
