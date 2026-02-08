# Brent Oil Price Change Point Analysis

## Project Overview

This project performs Bayesian change point analysis on historical Brent Crude Oil prices to identify significant regime shifts and relate them to major geopolitical and economic events.

**Dataset**: Brent Oil Prices (May 1987 - Present)  
**Objective**: Detect change points in oil price dynamics and correlate them with historical events

## Project Structure

```
change-point-analysis/
├── data/
│   ├── BrentOilPrices.csv          # Historical Brent crude oil prices
│   └── key_events.csv              # Major geopolitical/economic events
├── notebooks/
│   └── 01_initial_time_series_analysis.ipynb  # Initial analysis
├── docs/
│   ├── analysis_workflow.md        # Detailed analysis methodology
│   └── assumptions_and_limitations.md  # Project constraints
├── src/                            # Source code (future)
└── README.md
```

## Setup Instructions

### Prerequisites

- Python 3.8+
- pip package manager

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd change-point-analysis
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install required packages:
```bash
pip install pandas numpy matplotlib seaborn jupyter scipy statsmodels pymc arviz
```

### Running the Analysis

1. Start Jupyter Notebook:
```bash
jupyter notebook
```

2. Open and run `notebooks/01_initial_time_series_analysis.ipynb`

## Task 1 Deliverables (Interim Submission)

### Data Analysis Workflow and Event Research
- ✅ **Analysis Workflow**: Comprehensive methodology documented in `docs/analysis_workflow.md`
- ✅ **Key Events CSV**: 15 major events affecting oil prices in `data/key_events.csv`
- ✅ **Research Documentation**: Assumptions and limitations in `docs/assumptions_and_limitations.md`

### Time Series Analysis and Model Understanding
- ✅ **Trend Analysis**: Moving averages and decomposition
- ✅ **Stationarity Testing**: ADF and KPSS tests
- ✅ **Volatility Assessment**: Rolling standard deviation analysis
- ✅ **Change Point Model**: PyMC Bayesian switching model explanation

## Key Features

- **Exploratory Data Analysis**: Summary statistics, visualizations, missing data assessment
- **Time Series Decomposition**: Trend, seasonality, and residual components
- **Statistical Testing**: Stationarity tests (ADF, KPSS) for model validation
- **Volatility Analysis**: Identification of high/low volatility periods
- **Bayesian Modeling**: Change point detection using PyMC

## Methodology

The analysis follows a structured workflow:

1. **Data Loading & Cleaning**: Parse dates, validate data integrity
2. **Exploratory Analysis**: Visualize patterns and distributions
3. **Statistical Testing**: Test for stationarity and volatility clustering
4. **Change Point Detection**: Apply Bayesian switching models
5. **Event Correlation**: Relate detected change points to historical events

See `docs/analysis_workflow.md` for detailed methodology.

## Technologies Used

- **Data Processing**: pandas, numpy
- **Visualization**: matplotlib, seaborn
- **Statistical Analysis**: scipy, statsmodels
- **Bayesian Modeling**: PyMC, ArviZ
- **Development**: Jupyter Notebook

## Future Work

- Implement full PyMC change point model
- Validate model against known events
- Forecast future price regimes
- Interactive visualization dashboard

## License

This project is for educational purposes.

## Author

Mohammed Sultan

## References

- EIA Brent Crude Oil Price Data
- Historical geopolitical event timelines
- PyMC documentation on switching models
