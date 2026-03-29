# 💹 Price Checker App

A beginner-friendly Python application that helps you compare product prices across multiple e-commerce platforms and make smart purchasing decisions.

## ✨ Features

- **Price Comparison**: Compare prices from Amazon, Flipkart, Snapdeal, BuyHatke, and more
- **6-Month Analysis**: View historical price trends to identify patterns
- **Smart Recommendations**: AI-powered suggestions on whether to buy now or wait for sales
- **Sale Predictions**: Estimate future prices based on historical trends
- **Bookmarking**: Save products for quick reference and future tracking
- **Visual Analytics**: Beautiful charts and graphs to visualize price movements
- **Real-Time Updates**: Get current prices across platforms instantly

## 🚀 Quick Start

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Step 1: Install Python

**If Python is not installed:**

1. Visit [python.org](https://www.python.org/downloads/)
2. Download the latest Python installer for Windows
3. Run the installer
4. **⚠️ IMPORTANT**: Check the box "Add Python to PATH" before clicking Install
5. Click "Install Now"
6. After installation, restart your computer

**Verify installation:**
- Open a terminal and type: `python --version`
- It should show something like "Python 3.11.x"

### Installation

1. **Open the project folder in VS Code** (it's already open)

2. **Open a terminal** in VS Code (Ctrl + `)

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app:**
   ```bash
   streamlit run app.py
   ```

   The app will open in your default browser at `http://localhost:8501`

## 📖 How to Use

1. **Paste a Product URL**: Copy any product URL from Amazon, Flipkart, or other e-commerce sites and paste it in the text box
2. **Click Analyze**: Hit the 🔍 Analyze button to see the price analysis
3. **View Results**: 
   - See current prices across all platforms
   - Check 6-month price trends
   - Get AI-powered buying recommendations
   - View historical data in detailed tables
4. **Bookmark Products**: Click the ⭐ Bookmark button to save products for later
5. **Compare Over Time**: Revisit bookmarked products anytime to track price changes

## 📁 Project Structure

```
Price Checker App/
├── app.py              # Main Streamlit application
├── data.py             # Mock data generation and API functions
├── analysis.py         # Price analysis and recommendations
├── requirements.txt    # Python dependencies
├── README.md          # This file
└── .github/
    └── copilot-instructions.md  # VS Code Copilot instructions
```

## 🔧 What Each File Does

- **app.py**: The main user interface with Streamlit. This is what you see in the browser
- **data.py**: Handles getting product data. Currently uses mock (sample) data, but can be connected to real APIs later
- **analysis.py**: Analyzes prices and provides smart recommendations

## 🎓 Learning Resources for Beginners

### Streamlit
- [Streamlit Official Documentation](https://docs.streamlit.io)
- [Streamlit Cheat Sheet](https://docs.streamlit.io/library/cheatsheet)

### Python
- [Python Official Tutorial](https://docs.python.org/3/tutorial/)
- [Real Python](https://realpython.com) - Great beginner tutorials

### Data Analysis
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Plotly Visualization](https://plotly.com/python/)

## 🔄 Next Steps (Future Enhancement)

The current version uses **mock (sample) data** for demonstration. Here's how to upgrade:

1. **Connect Real APIs**
   - Amazon Product Advertising API
   - Flipkart Affiliate API
   - Other e-commerce site APIs

2. **Database Integration**
   - Store historical data in a database
   - Track price changes over time automatically

3. **More Features**
   - Email alerts when prices drop
   - Browser extension for quick price checks
   - Mobile app version

## 📝 Tips for First-Time Use

1. **If you get an error about modules not found**:
   ```bash
   pip install streamlit pandas numpy matplotlib plotly
   ```

2. **If the app doesn't open in browser**:
   - Check the terminal output - it will show the URL (usually `http://localhost:8501`)
   - Copy and paste that URL in your browser

3. **To stop the app**:
   - Press `Ctrl + C` in the terminal

## 🤝 Contributing

This is your learning project! Feel free to:
- Experiment with the code
- Add new features
- Modify the UI
- Connect real data sources

## 📄 License

This project is created for learning purposes.

---

**Happy price hunting! 🛒💰**
