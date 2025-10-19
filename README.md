# Personal Portfolio Optimizer

This project is a web application built using Streamlit that helps individual investors analyze and optimize their asset allocation using data from Yahoo Finance. The application allows users to input their current portfolio, define their risk tolerance, and provides insights into optimal asset allocation strategies.

## Features

- **Portfolio Input**: Users can enter their current portfolio using ISINs or tickers along with their respective weights.
- **Risk Tolerance Definition**: Users can define their risk tolerance to tailor the optimization process.
- **Optimization Engine**: Utilizes Modern Portfolio Theory to calculate the Efficient Frontier and determine optimal asset allocation.
- **Performance Comparison**: Compares the current portfolio against the optimized portfolio, providing key performance metrics.
- **Visual Insights**: Generates interactive charts to visualize the Efficient Frontier and performance metrics.

## Installation

To set up the project, follow these steps:

1. Clone the repository:
   ```
   git clone <repository-url>
   cd personal-portfolio-optimizer
   ```

2. Install Poetry if you haven't already:
   ```
   curl -sSL https://install.python-poetry.org | python3 -
   ```

3. Install the project dependencies:
   ```
   poetry install
   ```

## Usage

To run the application, use the following command:

```
poetry run streamlit run app/main.py
```

This will start the Streamlit server, and you can access the application in your web browser at `http://localhost:8501`.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.