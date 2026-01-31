# Forecasting Experiments

## Problem Statement
This project explores time-series forecasting using simple, interpretable baselines. The focus is on understanding trends, seasonality, and assumptions before applying complex models.

## Why Baselines Matter
Strong forecasting starts with simple baselines to:
- establish a reference point
- detect data leakage or unrealistic expectations
- compare against more complex models later

## Repository Structure
- `data/` — time-series datasets used for forecasting
- `src/` — baseline forecasting methods
- `notebooks/` — exploratory analysis and visualizations
- `reports/` — summaries and findings

## Forecasting Approach
1. Explore the time series
2. Establish baseline forecasts (naive, moving average)
3. Evaluate using simple error metrics
4. Iterate only if baselines are insufficient

## Quick Start
- Install dependencies: `python3 -m pip install -r requirements.txt`
- Run baseline forecasts: `python3 src/baseline.py`

## Trade-offs & Assumptions
- Prioritizes interpretability over model complexity
- Uses small datasets for clarity and reproducibility

## Future Work
- Extend baseline methods with classical time-series models (e.g., ARIMA) after validating assumptions such as stationarity and seasonality.
- Compare baseline performance against more advanced models to justify added complexity.

