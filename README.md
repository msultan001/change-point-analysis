# Brent Oil Price Change Point Analysis

## Project Overview

This project performs Bayesian change point analysis on historical Brent Crude Oil prices to identify significant regime shifts and relate them to major geopolitical and economic events.

**Dataset**: Brent Oil Prices (May 1987 - Present)  
**Objective**: Detect change points in oil price dynamics and correlate them with historical events

## Project Structure

```
change-point-analysis/
├── data/
│   ├── BrentOilPrices.csv          # Historical Brent crude oil prices (9,013 observations)
│   └── key_events.csv              # 15 major geopolitical/economic events with structured schema
├── notebooks/
│   └── 01_initial_time_series_analysis.ipynb  # Comprehensive time series analysis
├── docs/
│   ├── analysis_workflow.md        # Detailed analysis methodology with event table & stakeholder communication
│   └── assumptions_and_limitations.md  # Project constraints and assumptions
├── src/                            # Modular Python code with error handling
│   ├── __init__.py                 # Package initialization
│   ├── data_loader.py              # Data loading functions with validation
│   └── preprocessing.py            # Preprocessing pipeline with error handling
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
pip install pandas numpy matplotlib seaborn jupyter scipy statsmodels arviz
```

## Dashboard Setup (Task 3)

The project includes a Flask backend and a React frontend for visualizing the change point analysis results.

### Backend Setup
1. Navigate to the project root.
2. Install dependencies:
   ```bash
   pip install -r backend/requirements.txt
   ```
3. Run the Flask server:
   ```bash
   python backend/app.py
   ```
   The API will be available at `http://localhost:5000`.

### Frontend Setup
1. Navigate to the `frontend` directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```
   The dashboard will be available at `http://localhost:5173`.

### Quick Start
You can run both backend and frontend using the provided PowerShell script:
```powershell
./run_dashboard.ps1
```

### Running the Analysis

1. Start Jupyter Notebook:
```bash
jupyter notebook
```

2. Open and run `notebooks/01_initial_time_series_analysis.ipynb`

### Using Modular Code

The `src/` directory contains production-ready modular code:

```python
# Load data with error handling
from src.data_loader import load_brent_prices, load_events

prices = load_brent_prices('data/BrentOilPrices.csv')
events = load_events('data/key_events.csv')

# Preprocess data
from src.preprocessing import preprocess_for_modeling

processed_df, metadata = preprocess_for_modeling(prices)
print(f"Processed {metadata['n_observations']} observations")
print(f"Detected {metadata.get('outlier_count', 0)} outliers")
```

**Key Features**:
- Comprehensive error handling with custom exceptions
- Input validation and data quality checks
- Modular, reusable functions
- Detailed docstrings and type hints

## Task 1 Deliverables (Interim Submission)

### Data Analysis Workflow and Event Research
- ✅ **Analysis Workflow**: Comprehensive 9-page methodology in `docs/analysis_workflow.md`
  - Includes explicit event table structure with all 15 events displayed
  - Stakeholder communication strategy for 6 different audiences
- ✅ **Key Events Database**: Structured CSV with schema definition
  - **Columns**: Date, Event, Type, Expected_Impact, Description
  - **15 Events**: Gulf War (1990), Asian Crisis (1997), 9/11 (2001), Iraq War (2003), 2008 Crisis, Arab Spring (2010), COVID-19 (2020), Russia-Ukraine (2022), and more
  - Event selection criteria and data sources documented
- ✅ **Research Documentation**: Comprehensive assumptions and limitations

### Time Series Analysis and Model Understanding
- ✅ **Trend Analysis**: Moving averages and decomposition
- ✅ **Stationarity Testing**: ADF and KPSS tests
- ✅ **Volatility Assessment**: Rolling standard deviation analysis
- ✅ **Change Point Model**: PyMC Bayesian switching model explanation

## Key Features

### Modular Code Architecture

Production-ready Python modules in `src/` with:

**data_loader.py**:
- `load_brent_prices()`: Load and validate price data
- `load_events()`: Load structured event database
- Custom `DataLoadError` exception
- Comprehensive input validation
- Missing data handling strategies

**preprocessing.py**:
- `calculate_returns()`: Log and simple returns
- `make_stationary()`: Differencing transformations
- `detect_outliers()`: IQR, z-score, and MAD methods
- `add_moving_averages()`: Configurable MA windows
- `add_volatility()`: Rolling standard deviation
- `preprocess_for_modeling()`: Complete pipeline
- Custom `PreprocessingError` exception

### Analysis Features

- **Exploratory Data Analysis**: Summary statistics, visualizations, missing data assessment
- **Time Series Decomposition**: Trend, seasonality, and residual components
- **Statistical Testing**: Stationarity tests (ADF, KPSS) for model validation
- **Volatility Analysis**: Identification of high/low volatility periods
- **Bayesian Modeling**: Change point detection using PyMC
- **Event Database**: 15 key events with structured schema
- **Stakeholder Communication**: Tailored formats for 6 different audiences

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

