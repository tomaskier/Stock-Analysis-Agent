import streamlit as st
import pandas as pd
import os
from datetime import date
from thefuzz import process
from dotenv import load_dotenv
from stock_finance import generate_stock_report
from openai import OpenAI

# Load environment variables from .env file
load_dotenv()

# Load the data
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("stock_info.csv", sep=";")
        return df
    except FileNotFoundError:
        st.error("stock_info.csv not found. Please ensure the file is in the same directory.")
        return None

def run_stock_agent(ticker, purchase_price, date_of_purchase, historical_finance):
    """Run the stock buy/sell agent with the provided data."""
    
    # Initialize OpenAI client
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    # Prepare the system instruction
    system_instruction = """
Role
You are a stock analysis agent on a large-scale investment platform that evaluates millions of securities.

Objective
Your task is to determine whether this is an appropriate moment to sell the given stock.

Available information
You are provided with:

• Purchase price of the stock
• Date of purchase
• Historical stock price data
• Financial information about the company

Output requirement
Based on the available data, analyze the stock's performance and fundamentals and provide a clear sell recommendation, supported by concise reasoning.
"""
    
    # Prepare the user message with the stock data
    user_message = f"""
Stock Ticker: {ticker}

[Purchase price]
{purchase_price}

[Date of purchase]
{date_of_purchase}

[Historical stock price and financial information]
{historical_finance}
"""
    
    # Call OpenAI API
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_instruction},
            {"role": "user", "content": user_message}
        ],
        temperature=0.7,
        max_tokens=1500
    )
    
    # Extract and return the response
    return response.choices[0].message.content

def main():
    st.title("📊 Stock Analysis Tool")
    st.write("Enter a company name to find its stock ticker and get buy/sell recommendations.")

    df = load_data()

    if df is not None:
        company_name = st.text_input("Company Name", placeholder="e.g., Apple, Microsoft, Google")

        if company_name:
            # Get the list of names
            names = df["Name"].tolist()
            
            # Fuzzy search for top 5 matches
            matches = process.extract(company_name, names, limit=5)
            
            if matches:
                ticker = None
                selected_name = None
                
                # Check if the best match is perfect (score 100)
                best_match = matches[0]
                if best_match[1] == 100:
                    name = best_match[0]
                    result = df[df["Name"] == name]
                    if not result.empty:
                        ticker = result.iloc[0]["Ticker"]
                        selected_name = name
                        st.success(f"✅ Perfect Match: **{name}**")
                        st.header(f"Ticker: {ticker}")
                else:
                    st.warning("No perfect match found. Please select from the options below:")
                    # Create options list for selectbox
                    options = [f"{m[0]} (Score: {m[1]})" for m in matches]
                    selected_option = st.selectbox("Select Company:", options)
                    
                    if selected_option:
                        # Extract the name from the selected option (remove " (Score: ...)")
                        selected_name = selected_option.rsplit(" (Score:", 1)[0]
                        result = df[df["Name"] == selected_name]
                        
                        if not result.empty:
                            ticker = result.iloc[0]["Ticker"]
                            st.info(f"Selected: **{selected_name}**")
                            st.header(f"Ticker: {ticker}")
                
                # If we have a ticker, ask for period and purchase info
                if ticker:
                    st.divider()
                    
                    # Purchase Information Section
                    st.subheader("💰 Purchase Information")
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        purchase_price = st.number_input(
                            "Purchase Price ($)",
                            min_value=0.01,
                            value=100.0,
                            step=0.01,
                            help="The price at which you purchased the stock"
                        )
                    
                    with col2:
                        purchase_date = st.date_input(
                            "Purchase Date",
                            value=date(2022, 1, 1),
                            max_value=date.today(),
                            help="The date when you purchased the stock"
                        )
                    
                    st.divider()
                    st.subheader("📅 Select Analysis Period")
                    
                    period_options = {
                        "1 Day": "1d",
                        "5 Days": "5d",
                        "1 Month": "1mo",
                        "3 Months": "3mo",
                        "6 Months": "6mo",
                        "1 Year": "1y",
                        "2 Years": "2y",
                        "5 Years": "5y",
                        "Max": "max"
                    }
                    
                    selected_period_label = st.selectbox(
                        "Choose the historical data period:",
                        options=list(period_options.keys()),
                        index=2  # Default to 1 Month
                    )
                    
                    period = period_options[selected_period_label]
                    
                    if st.button("🤖 Analyze Stock (Buy/Sell Recommendation)", type="primary"):
                        with st.spinner(f"Generating analysis for {ticker}..."):
                            try:
                                # Generate the report
                                report = generate_stock_report(ticker, period)
                                
                                # Ensure data directory exists
                                os.makedirs("data", exist_ok=True)
                                
                                # Save to file
                                filename = os.path.join("data", f"{ticker}_{period}.md")
                                with open(filename, "w", encoding="utf-8") as f:
                                    f.write(report)
                                
                                st.success(f"✅ Report generated and saved to: `{filename}`")
                                
                                # Run the agent analysis
                                st.info("🤖 Running AI agent analysis...")
                                
                                # Convert date to string
                                date_str = purchase_date.strftime("%Y-%m-%d")
                                
                                # Run the agent
                                recommendation = run_stock_agent(
                                    ticker, purchase_price, date_str, report
                                )
                                
                                # Display the recommendation
                                st.divider()
                                st.subheader("📊 AI Agent Recommendation")
                                st.markdown(recommendation)
                                
                            except Exception as e:
                                st.error(f"❌ Error: {e}")
                                import traceback
                                st.code(traceback.format_exc())
            else:
                st.warning("No matches found.")

if __name__ == "__main__":
    main()
