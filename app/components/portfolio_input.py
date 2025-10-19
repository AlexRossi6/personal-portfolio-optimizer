from streamlit import st

def portfolio_input():
    st.header("Portfolio Input")
    
    st.subheader("Enter your current portfolio")
    
    # Input for asset tickers or ISINs
    assets = st.text_area("Enter asset tickers or ISINs (comma-separated):", "")
    
    # Input for asset weights
    weights = st.text_area("Enter asset weights (comma-separated):", "")
    
    if st.button("Submit"):
        if assets and weights:
            asset_list = [asset.strip() for asset in assets.split(",")]
            weight_list = [float(weight.strip()) for weight in weights.split(",")]
            
            if len(asset_list) != len(weight_list):
                st.error("The number of assets and weights must match.")
            else:
                st.success("Portfolio submitted successfully!")
                st.write("Assets:", asset_list)
                st.write("Weights:", weight_list)
        else:
            st.error("Please enter both assets and weights.")