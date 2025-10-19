def calculate_performance_metrics(portfolio_returns, risk_free_rate=0.01):
    expected_return = portfolio_returns.mean() * 252  # Annualize the return
    expected_volatility = portfolio_returns.std() * (252 ** 0.5)  # Annualize the volatility
    sharpe_ratio = (expected_return - risk_free_rate) / expected_volatility
    
    return expected_return, expected_volatility, sharpe_ratio

def display_performance_metrics(current_portfolio, optimized_portfolio):
    current_metrics = calculate_performance_metrics(current_portfolio)
    optimized_metrics = calculate_performance_metrics(optimized_portfolio)
    
    performance_data = {
        "Metric": ["Expected Annual Return", "Expected Annual Volatility", "Sharpe Ratio"],
        "Current Portfolio": current_metrics,
        "Optimized Portfolio": optimized_metrics
    }
    
    return performance_data