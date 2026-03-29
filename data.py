import pandas as pd
from datetime import datetime, timedelta
import random

def get_mock_product_data(url):
    """
    Generates mock historical price data for a product.
    In a real app, this would fetch data from actual APIs.
    """
    
    # Generate 6 months of historical data
    dates = pd.date_range(end=datetime.now(), periods=180, freq='D')
    
    # Extract product name from URL (simplified)
    url_lower = url.lower()
    if 'ac' in url_lower or 'air' in url_lower or 'conditioner' in url_lower:
        product_name = 'Air Conditioner'
        base_price = 28999
    elif 'amazon' in url_lower:
        product_name = 'Wireless Headphones'
        base_price = 2999
    elif 'flipkart' in url_lower:
        product_name = 'Smart Watch'
        base_price = 4999
    else:
        product_name = 'USB-C Cable'
        base_price = 499
    
    # Generate realistic price variations
    prices = []
    for i, date in enumerate(dates):
        # Add seasonal variation
        seasonal = base_price * (1 + 0.1 * (i / 180) * 0.5)
        # Add random fluctuations
        noise = base_price * random.uniform(-0.15, 0.15)
        # Prices dip on specific days (sale days)
        if date.day in [1, 15]:
            sale_discount = base_price * 0.2
        else:
            sale_discount = 0
        
        price = max(base_price * 0.7, seasonal + noise - sale_discount)
        prices.append(round(price, 2))
    
    df = pd.DataFrame({
        'Date': dates,
        'Amazon': [p * random.uniform(0.95, 1.05) for p in prices],
        'Flipkart': [p * random.uniform(0.95, 1.05) for p in prices],
        'Snapdeal': [p * random.uniform(0.95, 1.05) for p in prices],
        'BuyHatke': [p * random.uniform(0.95, 1.05) for p in prices],
    })
    
    return df, product_name

def get_current_prices(url):
    """Get current prices from different platforms"""
    
    df, product_name = get_mock_product_data(url)
    current_data = df.iloc[-1]
    
    prices = {
        'Amazon': current_data['Amazon'],
        'Flipkart': current_data['Flipkart'],
        'Snapdeal': current_data['Snapdeal'],
        'BuyHatke': current_data['BuyHatke'],
    }
    
    return prices, product_name
