import pandas as pd
from datetime import datetime, timedelta
import random
import requests
from bs4 import BeautifulSoup
import re
import hashlib

# Headers to avoid being blocked
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

def extract_product_name(url):
    """Extract product name from URL"""
    try:
        # Try to fetch and parse the page
        response = requests.get(url, headers=HEADERS, timeout=5)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Try to find title tag
        title = soup.find('title')
        if title:
            product_name = title.string.split('|')[0].strip()
            if product_name and len(product_name) > 3:
                return product_name
    except Exception as e:
        print(f"Error fetching product name: {e}")
    
    # Fallback: extract from URL
    product = url.split('/')[-1].replace('-', ' ').replace('_', ' ')[:50]
    return product if product and len(product) > 2 else 'Product'

def get_base_price_from_url(url):
    """
    Determine base price based on product type in URL.
    For unknown products, generate a consistent random price based on URL hash.
    """
    url_lower = url.lower()
    
    # Specific product type detection
    if 'washing' in url_lower and ('machine' in url_lower or 'washer' in url_lower):
        return 25999, 'Washing Machine'
    elif ('air' in url_lower and 'conditioner' in url_lower) or ('air' in url_lower and 'cooler' in url_lower):
        return 28999, 'Air Conditioner'
    elif 'tv' in url_lower or 'television' in url_lower:
        return 35000, 'Television'
    elif 'refrigerator' in url_lower or 'fridge' in url_lower:
        return 30000, 'Refrigerator'
    elif 'microwave' in url_lower:
        return 8000, 'Microwave'
    elif 'iphone' in url_lower or ('phone' in url_lower and 'mobile' in url_lower):
        return 40000, 'Mobile Phone'
    elif 'laptop' in url_lower or 'notebook' in url_lower:
        return 50000, 'Laptop'
    elif ('headphone' in url_lower or 'earphone' in url_lower) and 'wireless' in url_lower:
        return 5000, 'Wireless Headphones'
    elif 'watch' in url_lower and ('smart' in url_lower or 'smartwatch' in url_lower):
        return 10000, 'Smart Watch'
    else:
        # For any unknown product, generate a consistent random price based on URL
        hash_obj = hashlib.md5(url.encode())
        hash_int = int(hash_obj.hexdigest(), 16)
        random_price = (hash_int % 40000) + 5000  # Between 5000 and 45000
        
        # Extract product name
        product_name = extract_product_name(url)
        
        return random_price, product_name

def generate_historical_data(base_price, platforms=['Amazon', 'Flipkart', 'Snapdeal', 'BuyHatke']):
    """Generate realistic 6-month historical price data"""
    dates = pd.date_range(end=datetime.now(), periods=180, freq='D')
    
    data = {'Date': dates}
    
    # Generate prices for each platform
    for platform in platforms:
        prices = []
        for i, date in enumerate(dates):
            # Seasonal variation
            seasonal = base_price * (1 + 0.1 * (i / 180) * 0.5)
            # Random fluctuations (±15%)
            noise = base_price * random.uniform(-0.15, 0.15)
            # Sale days (discounts on 1st and 15th)
            if date.day in [1, 15]:
                sale_discount = base_price * 0.2
            else:
                sale_discount = 0
            
            price = max(base_price * 0.7, seasonal + noise - sale_discount)
            prices.append(round(price, 2))
        
        data[platform] = prices
    
    return pd.DataFrame(data)

def scrape_amazon_price(url):
    """Scrape price from Amazon"""
    try:
        response = requests.get(url, headers=HEADERS, timeout=5)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find price (try multiple selectors)
        price_element = soup.find('span', {'class': re.compile('a-price-whole')})
        if price_element:
            price_text = price_element.text.replace('₹', '').replace(',', '').strip()
            return float(price_text) if price_text else None
    except Exception as e:
        print(f"Error scraping Amazon: {e}")
    return None

def scrape_flipkart_price(url):
    """Scrape price from Flipkart"""
    try:
        response = requests.get(url, headers=HEADERS, timeout=5)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find price on Flipkart
        price_element = soup.find('div', {'class': re.compile('_30jeq3')})
        if price_element:
            price_text = price_element.text.replace('₹', '').replace(',', '').strip()
            return float(price_text) if price_text else None
    except Exception as e:
        print(f"Error scraping Flipkart: {e}")
    return None

def get_mock_product_data(url):
    """
    Generate mock product data for any URL.
    Each unique URL gets a unique base price.
    """
    # Get base price and product name based on URL
    base_price, product_name = get_base_price_from_url(url)
    
    # Generate historical data with this base price
    df = generate_historical_data(base_price)
    
    return df, product_name

def get_current_prices(url):
    """Get current prices from different platforms"""
    
    df, product_name = get_mock_product_data(url)
    current_data = df.iloc[-1]
    
    # Try to get real prices from Amazon/Flipkart
    amazon_price = scrape_amazon_price(url) if 'amazon' in url.lower() else None
    flipkart_price = scrape_flipkart_price(url) if 'flipkart' in url.lower() else None
    
    # Use scraped prices if available, otherwise use mock data
    prices = {
        'Amazon': amazon_price if amazon_price else current_data['Amazon'],
        'Flipkart': flipkart_price if flipkart_price else current_data['Flipkart'],
        'Snapdeal': current_data['Snapdeal'],
        'BuyHatke': current_data['BuyHatke'],
    }
    
    return prices, product_name
