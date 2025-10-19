import pytest
from app.optimization.optimizer import optimize_portfolio

def test_optimize_portfolio():
    # Test case 1: Basic portfolio optimization
    portfolio = {
        'AAPL': 0.4,
        'GOOGL': 0.3,
        'MSFT': 0.3
    }
    risk_tolerance = 0.5
    optimized_portfolio = optimize_portfolio(portfolio, risk_tolerance)
    
    assert isinstance(optimized_portfolio, dict)
    assert sum(optimized_portfolio.values()) == pytest.approx(1.0, rel=1e-2)

    # Test case 2: Portfolio with zero weights
    portfolio = {
        'AAPL': 0.0,
        'GOOGL': 0.0,
        'MSFT': 0.0
    }
    optimized_portfolio = optimize_portfolio(portfolio, risk_tolerance)
    
    assert optimized_portfolio == {}

    # Test case 3: Portfolio with negative weights
    portfolio = {
        'AAPL': -0.1,
        'GOOGL': 0.5,
        'MSFT': 0.6
    }
    optimized_portfolio = optimize_portfolio(portfolio, risk_tolerance)
    
    assert optimized_portfolio == {}

    # Test case 4: Single asset portfolio
    portfolio = {
        'AAPL': 1.0
    }
    optimized_portfolio = optimize_portfolio(portfolio, risk_tolerance)
    
    assert optimized_portfolio == {'AAPL': 1.0}