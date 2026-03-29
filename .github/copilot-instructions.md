# Price Checker App - Copilot Instructions

This is a Python Streamlit-based price comparison application for beginners.

## Project Overview
Users can paste product URLs from Amazon, Flipkart, and other e-commerce sites to:
- Compare prices across multiple platforms
- View historical price trends (6-month analysis)
- Get AI-powered recommendations on best time to buy
- Save favorite products for tracking

## Getting Started

### Step 1: Install Python First
1. Go to https://www.python.org/downloads/
2. Download and run the installer
3. **IMPORTANT**: Check "Add Python to PATH" during installation
4. Restart your computer after installation

### Step 2: Install Dependencies
Run in the VS Code terminal:
```bash
pip install -r requirements.txt
```

### Step 3: Run the App
```bash
streamlit run app.py
```

## Development Guidelines
- Keep code simple and well-documented for learning purposes
- Use Streamlit for the UI (built-in, low-complexity web framework)
- Mock data initially, real APIs can be integrated later
- Always run with `streamlit run app.py` to launch

## File Structure
- `app.py` - Main Streamlit application interface
- `data.py` - Mock data and API integration functions
- `analysis.py` - Price analysis and recommendation logic
- `requirements.txt` - Python dependencies
- `README.md` - Full documentation
- `SETUP.md` - Step-by-step setup instructions
