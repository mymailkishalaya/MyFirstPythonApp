import pandas as pd
from datetime import datetime, timedelta

def analyze_price_trends(df):
    """
    Analyze price trends over the past 6 months
    Returns statistics and recommendations
    """
    
    stats = {
        'min_price': df[['Amazon', 'Flipkart', 'Snapdeal', 'BuyHatke']].min().min(),
        'max_price': df[['Amazon', 'Flipkart', 'Snapdeal', 'BuyHatke']].max().max(),
        'avg_price': df[['Amazon', 'Flipkart', 'Snapdeal', 'BuyHatke']].mean().mean(),
        'current_price': df[['Amazon', 'Flipkart', 'Snapdeal', 'BuyHatke']].iloc[-1].mean(),
    }
    
    stats['min_date'] = df.loc[df[['Amazon', 'Flipkart', 'Snapdeal', 'BuyHatke']].stack().idxmin()[0]]['Date']
    
    return stats

def get_recommendation(df):
    """
    Provide buying recommendation based on price analysis
    """
    
    stats = analyze_price_trends(df)
    current_price = stats['current_price']
    min_price = stats['min_price']
    avg_price = stats['avg_price']
    
    # Calculate the percentage difference from minimum
    price_diff_from_min = ((current_price - min_price) / min_price) * 100
    
    # Determine recommendation
    if price_diff_from_min < 5:
        recommendation = "🟢 EXCELLENT DEAL! Buy now - this is close to the lowest price in 6 months"
        confidence = "Very High"
    elif price_diff_from_min < 10:
        recommendation = "🟢 GOOD DEAL! This is a reasonable price, consider buying"
        confidence = "High"
    elif price_diff_from_min < 20:
        recommendation = "🟡 MODERATE - You could wait for sales events like Diwali or Prime Day for better deals"
        confidence = "Medium"
    else:
        recommendation = "🔴 WAIT - Price is significantly higher than usual. Large sales typically happen every 30-45 days"
        confidence = "High"
    
    # Predict next sale price
    sale_discount = min_price * 0.85  # Typically 15% off during sales
    
    return {
        'recommendation': recommendation,
        'confidence': confidence,
        'predicted_sale_price': round(sale_discount, 2),
        'potential_savings': round(current_price - sale_discount, 2),
        'days_since_lowest_price': (datetime.now() - stats['min_date']).days if isinstance(stats['min_date'], str) else (datetime.now().date() - stats['min_date'].date()).days
    }

def find_best_platform(prices):
    """
    Find the platform with the best (lowest) price
    """
    best_platform = min(prices, key=prices.get)
    best_price = prices[best_platform]
    
    return best_platform, best_price

def get_price_history_by_platform(df):
    """
    Get individual platform price statistics
    """
    platforms = ['Amazon', 'Flipkart', 'Snapdeal', 'BuyHatke']
    
    stats = {}
    for platform in platforms:
        stats[platform] = {
            'min': df[platform].min(),
            'max': df[platform].max(),
            'avg': df[platform].mean(),
            'current': df[platform].iloc[-1],
        }
    
    return stats
