# Time-Series Forecasting Evaluation & Backtesting Report

> **SYNTHETIC DISCLOSURE:** Time-series telemetry and forecast models are demonstrated on synthetic data to validate SRE backtesting methodology, walk-forward validation, and zero-leakage ML engineering.

---

### 1. Executive Summary & Methodology
- **Validation Protocol:** Chronological Rolling-Origin Walk-Forward Validation.
- **Data Leakage Guarantee:** Strict temporal splitting. Zero future lookahead bias. Models at origin $t$ are fitted strictly on observations prior to $t$.
- **Forecast Horizon:** 3 days ahead.
- **Evaluation Metrics:** MAE (Mean Absolute Error), RMSE (Root Mean Squared Error), sMAPE (Symmetric Mean Absolute Percentage Error, zero-denominator safe).

---

### 2. Target 1: Daily Sync Failure Rate (%)
- **Selected Champion Model:** `naive`
- **Historical Data Points:** 7 daily observations.
- **Last Observed Failure Rate:** 4.90%

| Model Architecture | MAE (Lower is better) | RMSE | sMAPE (%) | Evaluated Splits |
| :--- | :--- | :--- | :--- | :--- |
| `naive` ⭐ (Selected) | 1.250 | 1.672 | 21.44% | 3 pts |
| `seasonal_naive` | 1.250 | 1.672 | 21.44% | 3 pts |
| `exponential_smoothing` | 1.406 | 1.569 | 23.07% | 3 pts |

---

### 3. Target 2: Daily Incident Volume (Incidents / Day)
- **Selected Champion Model:** `naive`
- **Historical Data Points:** 5 daily observations.
- **Last Observed Incident Volume:** 2.0

| Model Architecture | MAE | RMSE | sMAPE (%) | Evaluated Splits |
| :--- | :--- | :--- | :--- | :--- |
| `naive` ⭐ (Selected) | 0.667 | 0.816 | 88.89% | 3 pts |
| `seasonal_naive` | 0.667 | 0.816 | 88.89% | 3 pts |
| `exponential_smoothing` | N/A | N/A | N/A | Exponential Smoothing requires at least 3 historical points. |

---

### 4. Prediction Intervals & Empirical Uncertainty
- **Interval Methodology:** Empirical residual quantiles (2.5% to 97.5%) scaled by forecast step uncertainty.
- **Boundary Clamping:** Failure rate intervals are clamped to realistic bounds [0.0%, 100.0%]. Incident counts are bounded at >= 0.0.
- **Limitations:** Empirical residual intervals represent historical dispersion under stationary conditions and are not a theoretical guarantee against black-swan operational disruptions.
