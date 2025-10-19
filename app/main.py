import streamlit as st
from app.components.portfolio_input import portfolio_input
from app.data.yahoo_finance import fetch_data
from app.optimization.optimizer import optimize_portfolio
from app.utils.visualizations import plot_efficient_frontier
from app.comparison.performance import calculate_performance_metrics

def main():
    st.title("Personal Portfolio Optimizer")
    
    # Portfolio input
    portfolio = portfolio_input()
    
    # Risk tolerance input
    risk_tolerance = st.slider("Select your risk tolerance (0-100)", 0, 100, 50)
    
    # Fetch data
    if portfolio:
        data = fetch_data(portfolio)
        
        # Optimize portfolio
        optimized_portfolio = optimize_portfolio(data, risk_tolerance)
        
        # Calculate performance metrics
        metrics = calculate_performance_metrics(portfolio, optimized_portfolio)
        
        # Display results
        st.subheader("Performance Metrics")
        st.write(metrics)
        
        # Plot Efficient Frontier
        plot_efficient_frontier(data, optimized_portfolio)

if __name__ == "__main__":
    main()