
import pandas as pd
import matplotlib.pyplot as plt
import random
import math
# PART A: Load, Clean, and Inspect the Data
# Load the dataset
df = pd.read_csv("IndianHousePrices.csv")
# Extract the Price column and clean it
clean = []
for p in df['Price']:
    try:
        v = float(p)
        if v > 0:          # remove zero and negative values
            clean.append(v)
    except:
        pass               # skip missing / non-numeric entries
n = len(clean)
total = 0
for x in clean:
    total += x
mean = total / n
# ── Manual sample variance  s² = Σ(xᵢ − x̄)² / (n−1) ──
var_sum = 0
for x in clean:
    var_sum += (x - mean) ** 2
variance = var_sum / (n - 1)
# Standard deviation
std = math.sqrt(variance)
# Report descriptive statistics
print("=" * 45)
print("PART A – Descriptive Statistics")
print("=" * 45)
print(f"  Valid observations : {n}")
print(f"  Minimum price      : {min(clean):.2f}")
print(f"  Maximum price      : {max(clean):.2f}")
print(f"  Mean               : {mean:.4f}")
print(f"  Variance           : {variance:.4f}")
print(f"  Standard deviation : {std:.4f}")
print()
# Plot histogram of original data
plt.figure(figsize=(8, 5)) # size of histogram
#→ divides the data into 50 intervals/group
plt.hist(clean, bins=50, color='steelblue', edgecolor='black')
plt.title("Histogram of Original House Prices")
plt.xlabel("Price (Lakhs)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("plot_A_original.png", dpi=150) #saves graph as a  image file
plt.show() # for display 
# ─────────────────────────────────────────────────────────────
# PART B: Discussion of Original Data Distribution
#   (answered in the report – see comments below)
# ─────────────────────────────────────────────────────────────
# The distribution is right-skewed (positive skew):
#   - Most prices cluster at the lower end.
#   - A long right tail is caused by a few very expensive properties.
#   - This is typical of real-world housing data.
# ─────────────────────────────────────────────────────────────
# PART C: Sampling Distribution of the Sample Mean
# ─────────────────────────────────────────────────────────────
def sample_mean(sample):
    """Manually compute the mean of a list without using built-in sum() or mean()."""
    total = 0
    for x in sample:
        total += x
    return total / len(sample)
random.seed(42)   # set seed for reproducibility
for N in [5, 10, 30, 100]:
    means = []
    for _ in range(1000):
        # Draw N values with replacement 
        sample = [random.choice(clean) for _ in range(N)]
        # Compute and store the sample mean for 1000 repetitions
        means.append(sample_mean(sample))
    plt.figure(figsize=(8, 5))
    plt.hist(means, bins=50, color='darkorange', edgecolor='black')
    plt.title(f"Sampling Distribution of Sample Mean  (N = {N})")
    plt.xlabel("Sample Mean Price (Lakhs)")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(f"plot_C_N{N}.png", dpi=150) # saves image
    plt.show()
# ──────────────────────────────────────────────────────
# PART D: Standardised Sampling Distribution (Z-values)
# ──────────────────────────────────────────────────────
#   z = (x̄ − μ) / (σ / √N)
#   μ and σ come from the full cleaned dataset (calculated above).
for N in [10, 30, 100]:
    z_vals = []
    for _ in range(1000):
        # Draw N values with replacement
        sample = [random.choice(clean) for _ in range(N)] #_ used for any variable 
        # Manually compute the sample mean
        m = sample_mean(sample)
        # Standardise using the population mean and std of the cleaned data
        z = (m - mean) / (std / math.sqrt(N))
        z_vals.append(z)
    plt.figure(figsize=(8, 5))
    plt.hist(z_vals, bins=50, color='seagreen', edgecolor='black')
    plt.title(f"Standardised Z-value Distribution  (N = {N})")
    plt.xlabel("Z-value")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.savefig(f"plot_D_N{N}.png", dpi=150)
    plt.show()
print("All plots saved successfully.")
