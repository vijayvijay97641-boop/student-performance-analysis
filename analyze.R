# Student Performance Analysis Using R

# Load dataset
data <- read.csv("data/raw/student-mat.csv", sep = ";")

# Validate data
data$studytime <- as.numeric(data$studytime)
data$G3 <- as.numeric(data$G3)

data <- data[
  data$studytime %in% 1:4 &
    data$G3 >= 0 &
    data$G3 <= 20,
]

# Create study groups
data$high_study <- ifelse(data$studytime %in% c(3, 4), 1, 0)

high <- data$G3[data$high_study == 1]
low <- data$G3[data$high_study == 0]

# Descriptive statistics
cat("HIGH STUDY GROUP\n")
cat("Students:", length(high), "\n")
cat("Mean:", mean(high), "\n")
cat("SD:", sd(high), "\n")
cat("Median:", median(high), "\n")

cat("\nLOW STUDY GROUP\n")
cat("Students:", length(low), "\n")
cat("Mean:", mean(low), "\n")
cat("SD:", sd(low), "\n")
cat("Median:", median(low), "\n")

# Welch t-test
welch <- t.test(high, low, var.equal = FALSE)
cat("\nWELCH T-TEST\n")
print(welch)

# Mean difference
difference <- mean(high) - mean(low)
cat("\nMean Difference:", difference, "\n")

# Hedges' g
n1 <- length(high)
n2 <- length(low)

pooled_sd <- sqrt(
  ((n1 - 1) * var(high) + (n2 - 1) * var(low)) /
    (n1 + n2 - 2)
)

cohens_d <- difference / pooled_sd
correction <- 1 - (3 / (4 * (n1 + n2) - 9))
hedges_g <- correction * cohens_d

cat("Hedges g:", hedges_g, "\n")

# Adjusted regression
data$sex <- as.factor(data$sex)

model <- lm(
  G3 ~ high_study + age + sex + failures + absences,
  data = data
)

cat("\nADJUSTED REGRESSION\n")
print(summary(model))

# Mann-Whitney test
mann <- wilcox.test(high, low, exact = FALSE)
cat("\nMANN-WHITNEY TEST\n")
print(mann)

# Ordinal regression
ordinal_model <- lm(
  G3 ~ studytime + age + sex + failures + absences,
  data = data
)

cat("\nORDINAL REGRESSION\n")
print(summary(ordinal_model))

# Robustness analysis
threshold <- quantile(data$absences, 0.99)

trimmed <- data[data$absences <= threshold, ]

trimmed_high <- trimmed$G3[trimmed$high_study == 1]
trimmed_low <- trimmed$G3[trimmed$high_study == 0]

cat("\nROBUSTNESS ANALYSIS\n")
cat("Mean difference:", mean(trimmed_high) - mean(trimmed_low), "\n")

print(t.test(trimmed_high, trimmed_low))

# Save results
dir.create("reports", showWarnings = FALSE)

capture.output(
  summary(model),
  file = "reports/R_analysis_summary.txt"
)

cat("\nR ANALYSIS COMPLETED SUCCESSFULLY!\n")