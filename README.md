📊 Central Limit Theorem (CLT) using Indian Housing Data

📌 Project Overview

This project demonstrates the Central Limit Theorem (CLT) using real Indian housing price data. The implementation focuses on manual statistical computation and simulation using Python libraries. The goal is to show how sample means approach a normal distribution as sample size increases.

 🧰 Libraries Used

- pandas → Data loading and preprocessing  
- matplotlib → Data visualization and histograms  
- random → Random sampling with replacement  
- math → Mathematical operations (square root, variance, etc.)

📂 Dataset

- Dataset: Indian House Prices  
- Column used: Price (in Lakhs)

 Data Cleaning:
- Removed missing values  
- Removed non-numeric values  
- Removed zero and negative values  
- Final dataset size: 9,390 observations  

⚙️ Implementation Details

 📍 Data Loading & Cleaning
- Data loaded using `pandas.read_csv()`
- Manual filtering using loops (no built-in statistical shortcuts)

📍 Descriptive Statistics
Computed manually:
- Mean
- Variance
- Standard deviation

📍 Sampling Distribution (CLT Simulation)
- Random sampling with replacement using `random.choice()`
- Sample sizes used:
  - N = 5, 10, 30, 100
- 1000 iterations per sample size
- Sample means computed manually
- Histograms plotted using `matplotlib`

📍 Standardized Distribution (Z-values)
- Formula used:
  z = (x̄ − μ) / (σ / √N)
- Applied for:
  - N = 10, 30, 100
- Distribution visualized using histograms

 📊 Key Observations

- Original data is right-skewed  
- Sample means become more normal as N increases  
- Spread decreases with increasing sample size  
- Z-distributions converge toward N(0,1)  

 📈 Visual Outputs

Generated plots:
- Original data distribution
- Sampling distributions for different N values
- Standardized Z-value distributions

 🚀 How to Run
Clone the repository:
git clone https://github.com/Wania-Khalid/Housing-data-Investigation.git

Go to the project folder:
cd Housing-data-Investigation

Install required libraries:
pip install pandas matplotlib

Run the Python file:
python CEP_CLT_HousingPrices.py

The program will:
- Clean the dataset
- Compute statistical values (mean, variance, std)
- Generate sampling distributions
- Plot histograms for different sample sizes
- Save plots as PNG images in the folder
