# Interim Report: Brent Oil Price Change Point Analysis

**Project**: Bayesian Change Point Detection in Brent Crude Oil Prices  
**Author**: Mohammed Sultan  
**Date**: February 8, 2026  
**Status**: Task 1 Complete - Initial Analysis Phase

---

## 1. Business Objective and Stakeholder Value

**Birhan Energies** is a consultancy firm specializing in data-driven insights for the energy sector. This analysis identifies **regime changes** in Brent Crude Oil prices—moments when market dynamics fundamentally shift. By detecting these change points and correlating them with geopolitical and economic events, Birhan Energies delivers actionable intelligence to three key stakeholder groups:

**Investors & Portfolio Managers**: Change point identification enables proactive portfolio rebalancing. Recognizing transitions between low-volatility/high-price and high-volatility/low-price regimes informs sector rotation strategies, hedging decisions, and risk management frameworks. Expected deliverable: 15-20 page monthly research report with regime-specific investment recommendations.

**Policymakers & Energy Agencies**: Understanding how major events (wars, pandemics, OPEC decisions) trigger price regime shifts supports strategic reserve management, energy security planning, and crisis preparedness. Expected deliverable: 5-page quarterly policy brief with accessible language and risk indicators.

**Energy Companies**: Regime characterization (mean price, volatility, duration) aids capital expenditure planning, production scheduling, and financial forecasting. Expected deliverable: Interactive dashboard with real-time regime probability tracking and scenario analysis.

---

## 2. Completed Work and Initial Findings

### Data Analysis Workflow
Established comprehensive pipeline from data loading through change point modeling preparation:
- **Data Validation**: Loaded 9,013 daily Brent prices (May 1987 – present). Implemented modular Python code (`src/data_loader.py`, `src/preprocessing.py`) with error handling, input validation, and data quality checks.
- **Event Database**: Compiled structured dataset of 15 key events (1990-2023) including Gulf War, Asian Crisis, 9/11, 2008 Financial Crisis, COVID-19 pandemic, Russia-Ukraine war. Schema: Date, Event, Type (Geopolitical/Economic), Expected Impact, Description.

### Time Series Analysis Results

**Trend Analysis**: Three distinct eras visible through 365-day moving average (see Figure 1):
1. Low-price period (1987-1999): Mean ~$20/barrel
2. Super-cycle (2000-2014): Mean ~$60-80/barrel  
3. Volatile modern era (2014-present): Mean ~$50/barrel with extreme swings

![Figure 1: Brent Oil Prices with Moving Averages](docs/figure1_price_moving_averages.png)
*Figure 1 shows the full price history with 30-day, 90-day, and 365-day moving averages. Red dashed lines indicate major events, revealing clear transitions between price eras.*

**Stationarity Testing**: 
- Augmented Dickey-Fuller (ADF) test: Original price series non-stationary (p > 0.05)
- First-differenced series stationary (p < 0.01), confirming suitability for change point modeling
- KPSS test confirms these findings

**Volatility Assessment** (see Figure 2):
- Strong volatility clustering detected (high volatility persists over time)
- Major event dates align with volatility spikes (2008 crisis, 2020 pandemic show extreme volatility)
- 90th percentile volatility threshold: $7.50/barrel (30-day rolling std dev)
- Years with highest volatility: 2008 (103 high-vol days), 2020 (87 days), 1990 (64 days)

![Figure 2: Price and Volatility Patterns](docs/figure2_price_volatility.png)
*Figure 2 displays dual panels: price over time (top) and rolling volatility (bottom). Event markers (red lines) show strong temporal alignment between geopolitical shocks and volatility spikes.*

### Modeling Framework Established
Selected **PyMC Bayesian switching model** for change point detection:
- **Rationale**: Provides probabilistic change point locations with credible intervals, handles multiple regimes, quantifies uncertainty
- **Model structure**: Regime-switching normal distributions with parameters (μ, σ) for each regime
- **Inference**: Uses a statistical sampling technique called MCMC (Markov Chain Monte Carlo) with the NUTS algorithm—essentially, this method explores different possible change point scenarios and weights them by their likelihood given the observed data
- **Expected outputs**: Change point dates with 95% credible intervals (like confidence intervals in traditional statistics), regime-specific price/volatility estimates

**What is Bayesian inference?** Unlike traditional statistics that estimate single "best" values, Bayesian inference calculates probability distributions over all possible values. This means instead of saying "the change point is exactly March 15, 2008," we might say "there's a 95% chance the change point occurred between March 1-30, 2008, with March 15 being most likely." This uncertainty quantification is critical for risk-sensitive energy sector decisions.

---

## 3. Next Steps and Focus Areas

### Immediate Tasks (Weeks 2-3)

1. **Implement PyMC Model**: Code and execute 2-regime, 3-regime, and 4-regime switching models
2. **Model Validation**: 
   - Compare detected change points to known event dates
   - Assess model fit with posterior predictive checks
   - Select optimal number of regimes using WAIC/LOO criteria
3. **Event Correlation Analysis**: Statistically test temporal alignment between detected change points and event database

### Further Analysis

4. **Causal Investigation**: Examine lag structures—do events precede change points? How quickly do markets adjust?
5. **Regime Characterization**: Develop taxonomy of oil market regimes (e.g., "crisis mode," "stable supply era," "OPEC-driven period")
6. **Sensitivity Analysis**: Test robustness to outlier treatment, prior specifications, and alternative model formulations

### Dashboard Development (Task 3)

7. **Interactive Dashboard Implementation**:
   - **Backend (Flask)**: RESTful API endpoints serving change point data, regime characteristics, event correlations
   - **Frontend (React)**: Interactive visualizations with time range filters, regime highlighting, event annotations
   - **Key Features**: 
     - Real-time regime probability tracking
     - Scenario analysis tools ("what-if" event impact simulation)
     - Downloadable stakeholder-specific reports (investor briefs, policy summaries)
   - **Deployment**: Containerized application with CI/CD pipeline for continuous updates

### Limitations and Assumptions to Address

- **Data scope**: Current analysis limited to Brent prices only; consider adding WTI, production volumes, inventory data
- **Event selection**: 15 events may miss important but less-publicized market shifts; expand database or implement automated event detection
- **Causality**: Establish stronger causal frameworks (event studies, Granger causality) beyond temporal correlation
- **Model assumptions**: Test alternative distributions (Student-t for fat tails), add autoregressive components for serial correlation

---

## 4. Summary

**Status**: Foundation complete. Comprehensive data infrastructure, modular code, and rigorous initial analysis establish solid groundwork for Bayesian change point modeling.

**Key Deliverables Completed**:
- ✅ 9-page analysis workflow with explicit event table and stakeholder communication strategy
- ✅ Modular Python codebase with error handling (data_loader, preprocessing modules)
- ✅ Time series analysis confirming non-stationarity, volatility clustering, event correlation
- ✅ Change point modeling framework designed and documented

**Timeline**: Model implementation and validation targeted for completion by end of Week 3, enabling final report delivery with concrete change point findings, regime characterizations, and stakeholder-specific recommendations.

**Next Milestone**: Execute PyMC models and validate detected change points against historical events to quantify regime-switching dynamics in global oil markets.
