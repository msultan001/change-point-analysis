# Analysis Workflow: Brent Oil Price Change Point Detection

## Executive Summary

This document outlines the comprehensive workflow for analyzing Brent Crude Oil prices to detect change points—moments when the statistical properties of the time series shift significantly. The analysis combines exploratory data analysis, statistical testing, and Bayesian modeling to identify regime changes and correlate them with major geopolitical and economic events.

---

## 1. Data Loading and Preparation

### 1.1 Dataset Description
- **Source**: Brent Crude Oil historical prices
- **Time Period**: May 20, 1987 to Present
- **Frequency**: Daily observations
- **Variables**: Date, Price (USD per barrel)
- **Total Observations**: ~9,000+ daily price points

### 1.2 Data Loading Steps
1. **Import Data**: Read CSV file using pandas
2. **Parse Dates**: Convert date strings to datetime objects
3. **Set Index**: Use date column as time series index
4. **Sort Data**: Ensure chronological ordering
5. **Initial Inspection**: Display first/last records and basic info

### 1.3 Data Validation
- **Missing Values**: Identify and handle gaps in data
- **Duplicate Dates**: Check for and resolve duplicate entries
- **Data Types**: Verify numeric price values
- **Outlier Detection**: Identify anomalous price points
- **Range Validation**: Ensure prices fall within reasonable bounds

### 1.4 Data Cleaning
- Handle missing values (forward fill for weekends/holidays)
- Remove or document outliers
- Ensure consistent date formatting
- Create cleaned dataset for analysis

---

## 1.5 Event Database Structure

### Event Table Schema

Our structured event database contains 15 key geopolitical and economic events that potentially influenced Brent Oil prices. The table uses the following schema:

**Columns**:
- `Date` (YYYY-MM-DD): Exact date of the event
- `Event` (String): Short name/title of the event
- `Type` (Categorical): Either "Geopolitical" or "Economic"
- `Expected_Impact` (Categorical): "Increase", "Decrease", or "Mixed"
- `Description` (Text): Detailed explanation of the event and its oil market implications

### Complete Event Database (15 Events)

| Date | Event | Type | Expected Impact | Description |
|------|-------|------|----------------|-------------|
| 1990-08-02 | Gulf War Begins | Geopolitical | Increase | Iraq invades Kuwait, leading to major supply disruption concerns and oil price spike |
| 1997-07-02 | Asian Financial Crisis | Economic | Decrease | Financial crisis in East Asia leads to reduced demand and oil price collapse |
| 2001-09-11 | September 11 Attacks | Geopolitical | Increase | Terrorist attacks in US create uncertainty and temporary market disruption |
| 2003-03-20 | Iraq War | Geopolitical | Increase | US invasion of Iraq raises concerns about Middle East oil supply stability |
| 2008-09-15 | Global Financial Crisis | Economic | Decrease | Lehman Brothers collapse triggers global recession and dramatic oil demand drop |
| 2010-12-17 | Arab Spring Begins | Geopolitical | Increase | Political upheaval across Middle East and North Africa disrupts oil production |
| 2011-03-11 | Fukushima Nuclear Disaster | Economic | Mixed | Japan nuclear disaster shifts global energy policies and oil demand patterns |
| 2014-11-27 | OPEC Refuses Production Cut | Economic | Decrease | OPEC maintains production despite oversupply, triggering oil price crash |
| 2016-11-30 | OPEC Production Cut Agreement | Economic | Increase | OPEC agrees to first production cut since 2008 to stabilize prices |
| 2018-05-08 | US Exits Iran Nuclear Deal | Geopolitical | Increase | US reimposed sanctions on Iran reduce global oil supply |
| 2020-03-11 | COVID-19 Pandemic Declaration | Economic | Decrease | WHO declares pandemic, global lockdowns cause unprecedented demand collapse |
| 2020-04-20 | WTI Oil Price Goes Negative | Economic | Decrease | Historic negative oil prices due to storage capacity limits and demand destruction |
| 2021-02-15 | Texas Winter Storm | Economic | Increase | Extreme weather disrupts US oil production and refining capacity |
| 2022-02-24 | Russia-Ukraine War | Geopolitical | Increase | Russian invasion of Ukraine triggers sanctions and major supply concerns |
| 2023-10-07 | Israel-Hamas Conflict | Geopolitical | Increase | Conflict in Gaza raises concerns about broader Middle East stability |

**Event Selection Criteria**:
1. **Impact Magnitude**: Events with documented significant impact on oil markets
2. **Geographic Diversity**: Coverage of Middle East, Asia, North America, Europe
3. **Type Balance**: Mix of geopolitical (8 events) and economic (7 events) factors
4. **Temporal Coverage**: Spanning 1990-2023 to capture multiple market eras
5. **Causality Evidence**: Events with clear theoretical link to oil price dynamics

**Data Source**: Historical analysis from EIA reports, academic literature, and financial news archives

---

## 2. Exploratory Data Analysis (EDA)

### 2.1 Summary Statistics
- **Descriptive Statistics**: Mean, median, standard deviation, min/max
- **Temporal Coverage**: Confirm data spans full time period
- **Data Quality Metrics**: Completeness percentage, gap analysis

### 2.2 Visualization
1. **Full Time Series Plot**: Visualize entire price history
2. **Distribution Analysis**: Histogram and density plots of prices
3. **Box Plots**: Identify outliers and quartiles
4. **Year-over-Year Comparison**: Analyze yearly patterns

### 2.3 Initial Observations
- Identify periods of high/low prices
- Note visual change points or regime shifts
- Observe any cyclical patterns or trends
- Document major price movements

---

## 3. Time Series Analysis

### 3.1 Trend Analysis

**Objective**: Understand the long-term directional movement of oil prices

**Methods**:
1. **Moving Averages**:
   - 30-day MA: Short-term trends
   - 90-day MA: Medium-term trends
   - 365-day MA: Long-term trends
   
2. **Time Series Decomposition**:
   - Trend component extraction
   - Seasonal component (if present)
   - Residual component analysis

3. **Trend Visualization**:
   - Plot original series with overlaid moving averages
   - Separate decomposition components
   - Identify trend reversals

**Expected Insights**:
- Long-term price trajectory
- Periods of sustained growth/decline
- Trend stability assessment

### 3.2 Stationarity Testing

**Objective**: Determine if the time series has constant statistical properties over time

**Why It Matters**: Many time series models assume stationarity. Non-stationary series require transformation.

**Tests Applied**:

1. **Augmented Dickey-Fuller (ADF) Test**:
   - **Null Hypothesis**: Series has unit root (non-stationary)
   - **Interpretation**: p-value < 0.05 → reject null → stationary
   - Run on: original series, first differences
   
2. **KPSS Test** (Kwiatkowski-Phillips-Schmidt-Shin):
   - **Null Hypothesis**: Series is stationary
   - **Interpretation**: p-value > 0.05 → fail to reject → stationary
   - Complements ADF test

**Transformation Strategy**:
- If non-stationary: Apply first differencing
- Re-test transformed series
- Document transformation decisions

**Expected Results**: 
- Original series likely non-stationary (prices trend over time)
- First differences (price changes) likely stationary

### 3.3 Volatility Assessment

**Objective**: Identify periods of high/low price variability

**Methods**:

1. **Rolling Standard Deviation**:
   - Calculate 30-day rolling std dev
   - Calculate 90-day rolling std dev
   - Visualize volatility over time

2. **Volatility Clustering Detection**:
   - Identify periods where high volatility persists
   - Look for ARCH/GARCH effects

3. **Event Correlation**:
   - Compare high volatility periods to key events
   - Document volatility spikes

**Expected Insights**:
- Crisis periods typically show high volatility
- Stable periods show lower volatility
- Volatility may cluster during uncertainties

---

## 4. Change Point Model Approach

### 4.1 Model Selection Rationale

**Why Bayesian Change Point Analysis?**

1. **Flexibility**: Can detect multiple change points
2. **Uncertainty Quantification**: Provides probability distributions for change point locations
3. **Principled Approach**: Based on probabilistic framework
4. **Interpretability**: Results directly interpretable

### 4.2 PyMC Switching Model Overview

**Model Structure**:

```
Brent Price ∼ Normal(μ_regime, σ_regime)

Where regime switches at change points:
- Regime 1: μ₁, σ₁ (e.g., low price, low volatility)
- Regime 2: μ₂, σ₂ (e.g., high price, high volatility)
- ...
- Regime k: μₖ, σₖ
```

**Key Components**:

1. **Regime Parameters**:
   - Mean price (μ) for each regime
   - Standard deviation (σ) for each regime
   
2. **Change Points**:
   - Time indices where regime switches occur
   - Probability distribution for each change point
   
3. **Priors**:
   - Weakly informative priors on regime parameters
   - Uniform or ordered priors on change point locations

### 4.3 Model Implementation Strategy

**Steps**:

1. **Specify Model Architecture**:
   - Define number of regimes (start with 2-3)
   - Set priors on parameters
   
2. **Sample Posterior**:
   - Use MCMC (NUTS sampler in PyMC)
   - Run multiple chains for convergence
   - Collect posterior samples
   
3. **Check Convergence**:
   - R-hat statistics (should be ~1.0)
   - Trace plots
   - Effective sample size

4. **Extract Results**:
   - Posterior distributions for change points
   - Regime parameter estimates
   - Credible intervals

### 4.4 Expected Outputs

1. **Change Point Locations**:
   - Most probable dates of regime shifts
   - Uncertainty bounds (credible intervals)
   
2. **Regime Characteristics**:
   - Mean price for each regime
   - Volatility for each regime
   - Duration of each regime

3. **Model Diagnostics**:
   - Posterior predictive checks
   - Model fit assessment
   - Residual analysis

### 4.5 Interpretation Strategy

**Relating Change Points to Events**:

1. **Temporal Alignment**: Match detected change points to event dates
2. **Causal Analysis**: Assess whether events plausibly caused shifts
3. **Lag Consideration**: Account for delayed market reactions
4. **Multiple Factors**: Recognize multiple events may contribute

**Regime Interpretation**:

- **High Price, Low Volatility**: Stable high-demand periods
- **High Price, High Volatility**: Supply shocks, geopolitical crises
- **Low Price, Low Volatility**: Oversupply, stable low demand
- **Low Price, High Volatility**: Market uncertainty, transitions

---

## 5. Insight Generation

### 5.1 Synthesizing Results

**Integration Process**:

1. **Combine Analyses**: Merge findings from EDA, stationarity, volatility, and change points
2. **Event Correlation**: Link detected change points to historical events
3. **Market Narratives**: Develop coherent stories explaining regime shifts
4. **Pattern Recognition**: Identify recurring patterns across decades

### 5.2 Key Questions Addressed

- **When did major regime changes occur?**
- **What events triggered these changes?**
- **How volatile were different market periods?**
- **Can we characterize distinct oil market eras?**
- **What can history tell us about future risks?**

### 5.3 Deliverables

1. **Change Point Timeline**: Visual timeline of detected shifts and events
2. **Regime Characterization**: Summary table of each market regime
3. **Event Impact Assessment**: Analysis of how events affected prices
4. **Future Implications**: What patterns suggest for future analysis

### 5.4 Next Steps

1. **Model Refinement**: Iterate on change point model based on findings
2. **Validation**: Compare detected change points to known market turning points
3. **Forecasting**: Use regime information for future price predictions
4. **Interactive Dashboard**: Build tool for exploring results

---

## 6. Tools and Technologies

### Software Stack
- **Python 3.8+**: Core programming language
- **pandas**: Data manipulation and time series handling
- **NumPy**: Numerical computations
- **matplotlib/seaborn**: Visualization
- **statsmodels**: Statistical tests (ADF, KPSS)
- **PyMC**: Bayesian modeling and MCMC
- **ArviZ**: Bayesian model diagnostics and visualization
- **Jupyter**: Interactive analysis environment

### Development Environment
- Jupyter Notebook for exploratory analysis
- Git for version control
- Markdown for documentation

---

## 7. Stakeholder Communication Strategy

### Target Audiences and Deliverable Formats

Change point analysis results will be communicated to different stakeholder groups through tailored formats:

#### 7.1 Executive Summary (C-Suite, Board Members)

**Format**: 2-page executive brief  
**Contents**:
- Key findings (3-5 major change points identified)
- Business implications (risk assessment, strategic planning insights)
- Visualizations: Timeline of regimes with major events highlighted
- Recommended actions

**Delivery**: PDF report, quarterly board presentation slides

#### 7.2 Investment Research Report (Portfolio Managers, Analysts)

**Format**: 15-20 page detailed analytical report  
**Contents**:
- Full methodology description
- Statistical analysis results (posterior distributions, credible intervals)
- Regime characteristics (mean, volatility, duration for each period)
- Event correlation analysis
- Investment implications (sector rotation strategies, hedging recommendations)
- Forecasting insights for portfolio allocation
- Technical appendix with model diagnostics

**Delivery**: PDF report with embedded interactive plots, monthly email distribution

#### 7.3 Policymaker Brief (Government Energy Agencies)

**Format**: 5-page policy brief  
**Contents**:
- Market stability assessment
- Identification of crisis periods vs stable periods
- Geopolitical event impact analysis
- Policy implications (strategic reserves, energy security)
- Risk indicators and early warning signals
- Plain language explanations (minimal technical jargon)

**Delivery**: PDF brief, quarterly webinar presentations, policy portal dashboard

#### 7.4 Interactive Dashboard (Internal Analysts, Data Scientists)

**Format**: Web-based interactive application  
**Contents**:
- Real-time change point probability tracking
- Drill-down capability for specific time periods
- Event overlay toggle
- Regime classification probabilities
- Model diagnostic plots
- Data export functionality (CSV, Excel)
- API access for integration with other systems

**Technology**: Plotly Dash or Streamlit  
**Delivery**: Internal web server, updated daily

#### 7.5 Academic Publication (Research Community)

**Format**: Journal article (20-30 pages)  
**Contents**:
- Literature review
- Full methodological details
- Model specification and justification
- Reproducibility information (code, data availability)
- Comparison with alternative methods
- Limitations and future research directions

**Delivery**: Submission to Energy Economics, Journal of Applied Econometrics, or similar

#### 7.6 Public Communication (Media, General Public)

**Format**: Blog post, infographic, short video  
**Contents**:
- High-level findings in accessible language
- Visual timeline of oil price eras
- Contextualization with world events
- What it means for consumers (gas prices, heating costs)

**Delivery**: Company blog, LinkedIn, YouTube, press releases

### Communication Channels Summary

| Stakeholder | Primary Format | Frequency | Delivery Method | Technical Depth |
|-------------|---------------|-----------|-----------------|----------------|
| Executives | 2-page brief | Quarterly | PDF, Presentation | Low (high-level) |
| Investors/Analysts | 15-20 page report | Monthly | PDF, Email | High (detailed) |
| Policymakers | 5-page brief | Quarterly | PDF, Webinar | Medium (accessible) |
| Internal Teams | Interactive dashboard | Daily updates | Web app | High (exploratory) |
| Researchers | Journal article | One-time | Publication | Very High (reproducible) |
| Public | Blog/Infographic | Ad-hoc | Social media | Low (general interest) |

### Consistency Across Formats

All communications will maintain:
- **Consistent core findings**: Same identified change points across all formats
- **Transparent uncertainty**: Credible intervals reported where appropriate
- **Clear assumptions**: Documentation of model limitations
- **Visual branding**: Consistent color schemes and chart styles
- **Version control**: Date stamps and version numbers on all documents

---

## 8. Quality Assurance

### Code Quality
- Modular, reusable functions
- Clear variable names
- Comprehensive comments
- Separation of concerns

### Analysis Quality
- Multiple validation methods
- Sensitivity analysis
- Documented assumptions
- Reproducible results

### Documentation Quality
- Clear explanations
- Visual aids
- Step-by-step instructions
- References to methods

---

## 9. Summary

This workflow provides a systematic approach to analyzing Brent Oil prices for change points, combining classical time series methods with modern Bayesian techniques. The analysis proceeds from data understanding through exploratory analysis to sophisticated modeling, culminating in actionable insights about historical oil market regimes and their relationship to global events.
