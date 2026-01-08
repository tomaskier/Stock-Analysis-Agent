# 📊 Stock Analysis Agent

An intelligent stock analysis tool powered by AI that provides buy/sell recommendations based on historical data, financial metrics, and market trends.

## ✨ Features

- 🔍 **Smart Company Search**: Fuzzy search to find companies by name
- 📈 **Real-time Stock Data**: Fetches current prices and historical data from Yahoo Finance
- 💰 **Financial Analysis**: Displays balance sheets, P/E ratios, and key metrics
- 🤖 **AI-Powered Recommendations**: Uses GPT-4o-mini to analyze stocks and provide buy/sell advice
- 📊 **Interactive UI**: Clean Streamlit interface for easy interaction
- 📅 **Flexible Time Periods**: Analyze data from 1 day to maximum available history

## 🚀 Quick Start

### Prerequisites

- Python 3.13 or higher
- [uv](https://github.com/astral-sh/uv) package manager
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/stock_agent.git
   cd stock_agent
   ```

2. **Install uv** (if not already installed)
   ```bash
   # On Windows (PowerShell)
   powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
   
   # On macOS/Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

3. **Install dependencies**
   ```bash
   uv sync
   ```

4. **Set up your OpenAI API key**
   
   Create a `.env` file in the project root:
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` and add your OpenAI API key:
   ```env
   # OpenAI API Key for GPT-4o-mini
   # Get your API key from: https://platform.openai.com/api-keys
   OPENAI_API_KEY=sk-proj-your-actual-api-key-here
   ```
   
   > **Get your API key**: Sign up at [OpenAI Platform](https://platform.openai.com/signup) and create an API key at [API Keys](https://platform.openai.com/api-keys). New users get $5 in free credits!

### Running the App

```bash
uv run streamlit run agent.py
```

The app will open in your browser at `http://localhost:8501`

## 📖 How to Use

1. **Enter Company Name**
   - Type a company name (e.g., "Apple", "Microsoft", "Tesla")
   - The app will fuzzy-match and show the best results
   - Select the correct company if multiple matches appear

2. **Set Purchase Information**
   - **Purchase Price**: Enter the price you bought the stock at
   - **Purchase Date**: Select when you purchased the stock

3. **Choose Analysis Period**
   - Select from: 1 Day, 5 Days, 1 Month, 3 Months, 6 Months, 1 Year, 2 Years, 5 Years, or Max
   - Longer periods provide more historical context

4. **Get AI Recommendation**
   - Click "🤖 Analyze Stock (Buy/Sell Recommendation)"
   - The app will:
     - Fetch real-time stock data from Yahoo Finance
     - Generate a comprehensive financial report
     - Use AI to analyze the data
     - Provide a detailed buy/sell recommendation

5. **Review Results**
   - Stock report saved to `data/TICKER_PERIOD.md`
   - AI recommendation displayed in the app
   - Includes reasoning and analysis

## 📁 Project Structure

```
stock_agent/
├── agent.py              # Main Streamlit application
├── stock_finance.py      # Yahoo Finance data fetching
├── stock_info.csv        # Database of stock tickers and company names
├── .env                  # Environment variables (API keys)
├── .env.example          # Template for .env file
├── pyproject.toml        # Project dependencies
├── README.md             # This file
└── data/                 # Generated stock reports
```

## 💰 Cost Estimate

Using GPT-4o-mini:
- **Input**: $0.15 per 1M tokens
- **Output**: $0.60 per 1M tokens
- **Average cost per analysis**: ~$0.001 (less than a penny!)

With the $5 free credit, you can perform approximately **4,200 stock analyses** before needing to pay.

## 🛠️ Technologies Used

- **[Streamlit](https://streamlit.io/)**: Web interface
- **[OpenAI GPT-4o-mini](https://openai.com/)**: AI analysis engine
- **[yfinance](https://github.com/ranaroussi/yfinance)**: Stock data retrieval
- **[pandas](https://pandas.pydata.org/)**: Data manipulation
- **[thefuzz](https://github.com/seatgeek/thefuzz)**: Fuzzy string matching
- **[uv](https://github.com/astral-sh/uv)**: Fast Python package manager

## 📝 Example Usage

```python
# The app analyzes stocks like this:
Company: Apple Inc.
Purchase Price: $150.00
Purchase Date: 2024-01-01
Analysis Period: 3 Months

# AI provides recommendations such as:
"Based on the current stock price of $175.50 (up 17% from your purchase),
strong Q4 earnings, and positive market sentiment, this is a HOLD position.
Consider selling if price reaches $185 (target profit of 23%)..."
```

## 🔒 Security Notes

- Never commit your `.env` file to version control
- The `.env` file is already in `.gitignore`
- Keep your OpenAI API key private
- Rotate your API key if accidentally exposed

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Stock data provided by [Yahoo Finance](https://finance.yahoo.com/)
- AI analysis powered by [OpenAI](https://openai.com/)
- Built with ❤️ using Python and Streamlit

## 📧 Contact

For questions or support, please open an issue on GitHub.

---

**Disclaimer**: This tool is for educational and informational purposes only. It does not constitute financial advice. Always do your own research and consult with a qualified financial advisor before making investment decisions.
