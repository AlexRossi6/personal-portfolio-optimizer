from typing import List, Tuple
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def plot_efficient_frontier(returns: np.ndarray, risks: np.ndarray, optimal_weights: List[float]) -> None:
    plt.figure(figsize=(10, 6))
    plt.scatter(risks, returns, c=returns / risks, marker='o')
    plt.title('Efficient Frontier')
    plt.xlabel('Risk (Standard Deviation)')
    plt.ylabel('Return (Expected Annual Return)')
    
    optimal_return = np.dot(optimal_weights, returns)
    optimal_risk = np.sqrt(np.dot(optimal_weights, np.dot(np.cov(returns), optimal_weights)))
    
    plt.scatter(optimal_risk, optimal_return, color='r', marker='*', s=200, label='Optimal Portfolio')
    plt.legend()
    plt.grid()
    plt.show()

def plot_portfolio_comparison(current_portfolio: pd.Series, optimized_portfolio: pd.Series) -> None:
    portfolio_df = pd.DataFrame({
        'Current Portfolio': current_portfolio,
        'Optimized Portfolio': optimized_portfolio
    })
    
    portfolio_df.plot(kind='bar', figsize=(10, 6))
    plt.title('Portfolio Comparison')
    plt.xlabel('Assets')
    plt.ylabel('Weights')
    plt.xticks(rotation=45)
    plt.legend()
    plt.grid()
    plt.show()

def plot_performance_metrics(metrics: dict) -> None:
    metrics_df = pd.DataFrame(metrics, index=[0])
    metrics_df.plot(kind='bar', figsize=(10, 6))
    plt.title('Performance Metrics Comparison')
    plt.ylabel('Value')
    plt.xticks(rotation=0)
    plt.grid()
    plt.show()