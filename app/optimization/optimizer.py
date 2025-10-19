from scipy.optimize import minimize
import numpy as np
import pandas as pd

class PortfolioOptimizer:
    def __init__(self, returns, risk_tolerance):
        self.returns = returns
        self.risk_tolerance = risk_tolerance
        self.num_assets = len(returns.columns)

    def portfolio_performance(self, weights):
        portfolio_return = np.sum(self.returns.mean() * weights) * 252
        portfolio_volatility = np.sqrt(np.dot(weights.T, np.dot(self.returns.cov() * 252, weights)))
        return portfolio_return, portfolio_volatility

    def negative_sharpe_ratio(self, weights):
        portfolio_return, portfolio_volatility = self.portfolio_performance(weights)
        return - (portfolio_return - self.risk_tolerance * portfolio_volatility)

    def optimize_portfolio(self):
        constraints = ({'type': 'eq', 'fun': lambda x: np.sum(x) - 1})
        bounds = tuple((0, 1) for asset in range(self.num_assets))
        initial_weights = [1. / self.num_assets] * self.num_assets

        optimal = minimize(self.negative_sharpe_ratio, initial_weights, method='SLSQP', bounds=bounds, constraints=constraints)
        return optimal.x if optimal.success else None

    def efficient_frontier(self, num_points=100):
        results = np.zeros((3, num_points))
        weights_record = []

        for i in range(num_points):
            weights = np.random.random(self.num_assets)
            weights /= np.sum(weights)
            weights_record.append(weights)

            portfolio_return, portfolio_volatility = self.portfolio_performance(weights)
            results[0, i] = portfolio_return
            results[1, i] = portfolio_volatility
            results[2, i] = (portfolio_return - self.risk_tolerance * portfolio_volatility)

        return results, weights_record