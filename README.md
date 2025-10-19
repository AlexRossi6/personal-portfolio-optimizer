# Personal Portfolio Optimizer

A Streamlit web application that helps individual investors analyze and optimize their asset allocation using historical data from Yahoo Finance. Users input their current portfolio, define a risk tolerance, and receive data-driven allocation recommendations based on Modern Portfolio Theory (MPT) and related risk measures.

## Key Features

- Portfolio input by ISINs or tickers with weights
- Risk tolerance defined as maximum annualized volatility or maximum expected annual loss (VaR / CVaR)
- Optimization engine that builds the Efficient Frontier and returns optimized allocations
- Side-by-side performance comparison (current vs optimized)
- Interactive visualizations: Efficient Frontier, allocation breakdown, contribution to risk/return
- Exportable results (CSV) and simple rebalancing/turnover estimates

## Strategy

This project follows a practical, investor-focused strategy using well-established financial mathematics:

- Data source
  - Historical adjusted close price data retrieved from Yahoo Finance (via yfinance).
  - Compute log or simple returns (configurable) from adjusted close prices.

- Return & risk estimation
  - Compute periodic returns (e.g., daily) and annualize expected returns and covariance (configurable trading days).
  - Optional robust covariance estimation (shrinkage) to reduce estimation error for small samples.

- Optimization objectives
  - Construct the Efficient Frontier: maximize return for a given volatility or minimize volatility for a given expected return.
  - Allow target definitions by:
    - Maximum target annualized volatility (sigma)
    - Maximum expected annual loss (Value-at-Risk or CVaR) as an alternative risk constraint

- Constraints & options
  - Weights sum to 1.
  - Optional long-only constraint (no shorting).
  - Optional per-asset min/max bounds to reflect practical constraints.

- Outputs & metrics
  - Optimized weights for the chosen risk level.
  - Comparison metrics for current vs optimized portfolio:
    - Expected annual return
    - Expected annual volatility
    - Sharpe ratio (configurable risk-free rate)
    - VaR / CVaR at configurable confidence levels
  - Visuals:
    - Efficient Frontier plot with current portfolio point
    - Allocation pie/bars and contribution charts

- Practical concerns
  - Simple turnover estimate and rebalancing suggestions.
  - Recommend regular re-estimation cadence and validation using backtest or rolling-window evaluation.

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd personal-portfolio-optimizer
   ```

2. Install Poetry (if needed):
   ```
   curl -sSL https://install.python-poetry.org | python3 -
   ```

3. Install dependencies:
   ```
   poetry install
   ```

## Export requirements.txt (for Streamlit hosts)

Keep Poetry as the single source of truth and export a requirements.txt when needed:

- Runtime deps only:
  ```
  poetry export -f requirements.txt --output requirements.txt --without-hashes
  ```

- Include dev deps:
  ```
  poetry export -f requirements.txt --output requirements-dev.txt --without-hashes --dev
  ```

If your Poetry lacks export support, install the export plugin:
```
poetry self add poetry-plugin-export
```

## Usage

Run the Streamlit app locally:

```
poetry run streamlit run app/main.py
```

Open http://localhost:8501 in your browser.

## Running Tests & Linting

- Run tests:
  ```
  poetry run pytest
  ```

- Run Ruff (formatting + linting):
  ```
  poetry run ruff .
  ```

## CI

A recommended GitHub Actions workflow runs Ruff and pytest on push / PR to main. Place the workflow at `.github/workflows/ci.yml`. Example:

```yaml
name: CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  lint-and-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.8'
      - name: Install Poetry
        run: pip install poetry
      - name: Install dependencies
        run: poetry install
      - name: Run Ruff
        run: poetry run ruff .
      - name: Run Pytest
        run: poetry run pytest
```

## Contributing

Contributions welcome — open an issue or submit a pull request. Use Poetry for dependency management and Ruff for formatting/linting.

## License

MIT — see the LICENSE file for details.