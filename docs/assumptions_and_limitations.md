# Assumptions and Limitations

This document outlines the key assumptions underlying our analysis and acknowledges important limitations that should be considered when interpreting results.

---

## Assumptions

### 1. Data Quality Assumptions

#### 1.1 Price Accuracy
- **Assumption**: Reported Brent Oil prices accurately reflect market conditions
- **Rationale**: Data sourced from reputable financial databases
- **Risk**: Potential reporting errors or data collection issues
- **Mitigation**: Cross-reference major price movements with historical records

#### 1.2 Data Completeness
- **Assumption**: Missing data points are missing at random (MAR)
- **Rationale**: Gaps primarily occur during weekends and holidays when markets are closed
- **Risk**: Non-random missing data could bias results
- **Mitigation**: Document all missing data patterns; use forward-fill for market closures

#### 1.3 Price Continuity
- **Assumption**: Daily prices represent continuous market dynamics
- **Rationale**: Brent is a highly liquid, globally traded commodity
- **Risk**: Overnight gaps and market discontinuities
- **Mitigation**: Acknowledge that daily data may miss intraday volatility

### 2. Event Impact Assumptions

#### 2.1 Event Relevance
- **Assumption**: Selected events have material impact on oil prices
- **Rationale**: Events chosen based on historical market analysis and domain knowledge
- **Risk**: Omission of significant but less-publicized events
- **Mitigation**: Include diverse event types (geopolitical, economic, natural disasters)

#### 2.2 Event Timing
- **Assumption**: Event dates represent when market impact begins
- **Rationale**: Markets often react quickly to news
- **Risk**: 
  - Information may leak before official dates
  - Market reactions may be delayed
  - Anticipatory movements may precede events
- **Mitigation**: Allow for temporal uncertainty in event-change point correlation

#### 2.3 Event Attribution
- **Assumption**: Change points can be attributed to specific events
- **Rationale**: Major events coincide with price regime shifts
- **Risk**: 
  - Multiple simultaneous factors
  - Correlation ≠ causation
  - Confounding variables
- **Mitigation**: Use language of correlation, not causation; acknowledge complexity

### 3. Model Assumptions

#### 3.1 Regime Switching
- **Assumption**: Oil markets operate in distinct regimes with different statistical properties
- **Rationale**: Empirical observation of different market eras
- **Risk**: Reality may be more continuous than discrete regimes
- **Mitigation**: Test multiple model specifications

#### 3.2 Normal Distribution
- **Assumption**: Within each regime, prices follow normal distribution
- **Rationale**: Central limit theorem; computational tractability
- **Risk**: 
  - Fat tails in real price distributions
  - Extreme events more common than normal distribution predicts
- **Mitigation**: Check residuals; consider alternative distributions if needed

#### 3.3 Independence of Observations
- **Assumption**: After accounting for regimes, observations are conditionally independent
- **Rationale**: Model simplification
- **Risk**: Time series autocorrelation may violate this assumption
- **Mitigation**: Check residuals for autocorrelation; consider adding AR components

#### 3.4 Stationarity Windows
- **Assumption**: Within sufficiently short windows, statistical properties are stable
- **Rationale**: Enables local statistical testing
- **Risk**: Choosing wrong window size
- **Mitigation**: Test multiple window sizes; document sensitivity

### 4. Temporal Assumptions

#### 4.1 Historical Stability
- **Assumption**: Historical patterns provide insight into current/future dynamics
- **Rationale**: Markets exhibit recurring patterns
- **Risk**: Fundamental market structure may change over time
- **Mitigation**: Focus on recent decades; note structural changes

#### 4.2 Event Similarity
- **Assumption**: Similar events produce similar market responses
- **Rationale**: Market psychology and fundamentals
- **Risk**: Each event has unique characteristics
- **Mitigation**: Treat each event individually while noting patterns

---

## Limitations

### 1. Data Limitations

#### 1.1 Historical Coverage
- **Limitation**: Data begins in 1987, missing earlier oil crises (1970s)
- **Impact**: Cannot analyze famous 1973 oil embargo or 1979 Iranian Revolution
- **Implication**: Limited long-term historical context

#### 1.2 Single Asset Focus
- **Limitation**: Analysis focuses only on Brent Crude prices
- **Impact**: 
  - Misses WTI, Dubai, or regional price dynamics
  - Ignores related markets (natural gas, refined products)
- **Implication**: Incomplete picture of global energy markets

#### 1.3 Price-Only Analysis
- **Limitation**: Only price data used; no volume, inventory, or production data
- **Impact**: Cannot assess supply-demand balance directly
- **Implication**: Limited ability to explain price movements mechanistically

#### 1.4 Currency Effects
- **Limitation**: Prices in USD only; no adjustment for exchange rates or inflation
- **Impact**: Real purchasing power changes not captured
- **Implication**: Non-USD consumers experience different price dynamics

### 2. Methodological Limitations

#### 2.1 Change Point Detection Sensitivity
- **Limitation**: Number of regimes must be specified a priori
- **Impact**: May miss subtle regime shifts or over-fit with too many regimes
- **Implication**: Results depend on model specification choices

#### 2.2 Computational Constraints
- **Limitation**: Bayesian MCMC can be computationally intensive
- **Impact**: 
  - Long run times for complex models
  - May limit model complexity or number of change points tested
- **Implication**: Practical constraints on model exploration

#### 2.3 Model Selection Uncertainty
- **Limitation**: Multiple valid model specifications possible
- **Impact**: Different models may identify different change points
- **Implication**: Results have inherent model uncertainty

#### 2.4 Validation Challenges
- **Limitation**: No held-out future data for validation (at interim stage)
- **Impact**: Cannot test predictive performance
- **Implication**: Focus is on descriptive, not predictive, analysis

### 3. Analytical Scope Limitations

#### 3.1 Causal Inference
- **Limitation**: Observational data; cannot establish causation definitively
- **Impact**: Can correlate events with change points but cannot prove causation
- **Implication**: Findings are suggestive, not conclusive

#### 3.2 Multivariate Factors
- **Limitation**: Does not model multiple explanatory variables simultaneously
- **Impact**: Cannot quantify relative contributions of different factors
- **Implication**: Simplified view of complex reality

#### 3.3 Time Horizon
- **Limitation**: Analysis focuses on historical data up to present
- **Impact**: Cannot predict future regime shifts
- **Implication**: Backward-looking analysis

#### 3.4 Event Database Completeness
- **Limitation**: Limited to 15 key events; many other events not included
- **Impact**: Incomplete event coverage
- **Implication**: Some change points may not align with identified events

### 4. Interpretation Limitations

#### 4.1 Hindsight Bias
- **Limitation**: Analyzing historical data with knowledge of outcomes
- **Impact**: May overestimate predictability of events
- **Implication**: Real-time analysis would be more challenging

#### 4.2 Narrative Fallacy
- **Limitation**: Temptation to construct compelling stories ex post
- **Impact**: May over-interpret coincidental patterns
- **Implication**: Skepticism required when interpreting event-change point matches

#### 4.3 Generalization
- **Limitation**: Results specific to Brent oil prices
- **Impact**: May not generalize to other commodities or assets
- **Implication**: Findings are domain-specific

### 5. Project Scope Limitations

#### 5.1 Interim Stage
- **Limitation**: This is an interim submission; full model not yet implemented
- **Impact**: 
  - Change point model explained but not executed
  - No actual detected change points yet
- **Implication**: Analysis is preparatory; main results pending

#### 5.2 Time Constraints
- **Limitation**: Limited time for comprehensive analysis
- **Impact**: 
  - Cannot explore all possible model specifications
  - Limited sensitivity analysis
- **Implication**: Focused on core deliverables

#### 5.3 Documentation Depth
- **Limitation**: Written documentation cannot capture all nuances
- **Impact**: Some analytical details may be abbreviated
- **Implication**: Code and notebooks provide additional context

---

## Risk Mitigation Strategies

### 1. Transparency
- Document all assumptions explicitly
- Acknowledge limitations upfront
- Provide clear methodology

### 2. Validation
- Use multiple statistical tests where possible
- Compare results across different model specifications
- Cross-reference findings with historical literature

### 3. Sensitivity Analysis
- Test robustness to different parameter choices
- Evaluate impact of outliers
- Assess effect of different time windows

### 4. Iterative Refinement
- Start with simple models
- Add complexity as needed
- Document all modeling decisions

---

## Implications for Users

### When Using These Results:

1. **Exercise Caution**: Results are exploratory and subject to model assumptions
2. **Consider Context**: Always interpret findings within broader market context
3. **Acknowledge Uncertainty**: Statistical results come with uncertainty ranges
4. **Avoid Over-Interpretation**: Correlation does not imply causation
5. **Seek Additional Information**: Supplement analysis with domain expertise

---

## Future Work to Address Limitations

### Planned Enhancements:

1. **Expand Data Sources**:
   - Include WTI and other crude benchmarks
   - Add fundamental data (production, inventory, consumption)
   - Incorporate sentiment indices

2. **Model Improvements**:
   - Test alternative distributions (Student-t, mixture models)
   - Add autoregressive components
   - Implement model averaging techniques

3. **Validation**:
   - Out-of-sample testing
   - Comparison with other change point algorithms
   - Expert review of detected change points

4. **Causal Analysis**:
   - Event study methodology
   - Granger causality tests
   - Structural break tests

5. **Interactive Tools**:
   - Dashboard for exploring results
   - Sensitivity analysis tools
   - Real-time updating as new data arrives

---

## Conclusion

While this analysis is subject to important assumptions and limitations, it provides a systematic, transparent approach to understanding Brent Oil price dynamics. By explicitly acknowledging these constraints, we enable informed interpretation of results and set the stage for future enhancements.

**Key Takeaway**: All models are simplified representations of reality. The value lies not in perfect prediction, but in systematic exploration and disciplined reasoning about complex phenomena.
