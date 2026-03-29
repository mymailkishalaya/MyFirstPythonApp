import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from data import get_mock_product_data, get_current_prices
from analysis import analyze_price_trends, get_recommendation, find_best_platform, get_price_history_by_platform

# Clear cache on page reload to ensure fresh data
st.cache_data.clear()

# Page configuration
st.set_page_config(
    page_title="Price Checker",
    page_icon="💹",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)

# Title and description
col1, col2 = st.columns([3, 1])
with col1:
    st.title("💹 Price Checker")
    st.markdown("### Smart price comparison across e-commerce platforms")
with col2:
    st.image("https://via.placeholder.com/100", width=100)

st.markdown("---")

# Sidebar for bookmarked products
st.sidebar.title("📌 Bookmarked Products")
if 'bookmarked' not in st.session_state:
    st.session_state.bookmarked = []

if st.session_state.bookmarked:
    st.sidebar.write("Your saved products:")
    for i, product in enumerate(st.session_state.bookmarked):
        if st.sidebar.button(f"📦 {product['name']}", key=f"bookmark_{i}"):
            st.session_state.selected_product = product['url']
else:
    st.sidebar.info("No bookmarked products yet. Add one using the main interface!")

st.sidebar.markdown("---")

# Main interface
st.header("🔍 Enter Product URL")

col1, col2 = st.columns([4, 1])
with col1:
    product_url = st.text_input(
        "Paste a product URL from Amazon, Flipkart, or other e-commerce sites:",
        placeholder="https://www.amazon.in/...",
        label_visibility="collapsed"
    )
with col2:
    search_button = st.button("🔍 Analyze", use_container_width=True)

# Process the URL
if product_url or (search_button and product_url):
    st.markdown("---")
    
    # Get data
    df, product_name = get_mock_product_data(product_url)
    prices, _ = get_current_prices(product_url)
    stats = analyze_price_trends(df)
    recommendation = get_recommendation(df)
    best_platform, best_price = find_best_platform(prices)
    platform_stats = get_price_history_by_platform(df)
    
    # Product header
    st.header(f"📦 {product_name}")
    
    # Bookmark button
    if st.button("⭐ Bookmark this product"):
        if product_url not in [p['url'] for p in st.session_state.bookmarked]:
            st.session_state.bookmarked.append({'name': product_name, 'url': product_url})
            st.success(f"✅ {product_name} bookmarked!")
        else:
            st.info("Already bookmarked!")
    
    st.markdown("---")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(label="💰 Current Best Price", value=f"₹{best_price:,.0f}", delta=f"On {best_platform}")
    
    with col2:
        st.metric(label="📈 6-Month Average", value=f"₹{stats['avg_price']:,.0f}")
    
    with col3:
        st.metric(label="🏆 Lowest Price", value=f"₹{stats['min_price']:,.0f}", delta=f"{recommendation['days_since_lowest_price']} days ago")
    
    with col4:
        st.metric(label="📊 Highest Price", value=f"₹{stats['max_price']:,.0f}")
    
    st.markdown("---")
    
    # AI Recommendation
    st.header("🤖 AI Shopping Recommendation")
    
    recommendation_box = f"""
    ### {recommendation['recommendation']}
    
    **Confidence Level:** {recommendation['confidence']}
    
    - **Potential Savings:** ₹{recommendation['potential_savings']:,.0f} if you wait for next sale
    - **Predicted Sale Price:** ₹{recommendation['predicted_sale_price']:,.0f}
    - **Days Since Lowest Price:** {recommendation['days_since_lowest_price']} days
    """
    
    st.info(recommendation_box)
    
    st.markdown("---")
    
    # Price comparison across platforms
    st.header("🏪 Current Prices by Platform")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Create price comparison bar chart
        price_data = pd.DataFrame({
            'Platform': list(prices.keys()),
            'Price': list(prices.values())
        })
        
        fig = px.bar(
            price_data,
            x='Platform',
            y='Price',
            color='Price',
            color_continuous_scale='RdYlGn_r',
            text='Price',
            title="Current Prices Across Platforms"
        )
        fig.update_traces(texttemplate='₹%{text:.0f}', textposition='outside')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Platform statistics
        st.subheader("Platform Statistics (6 months)")
        
        platform_df = pd.DataFrame(platform_stats).T
        platform_df = platform_df.round(2)
        platform_df.columns = ['Min Price', 'Max Price', 'Avg Price', 'Current Price']
        
        st.dataframe(platform_df, use_container_width=True)
    
    st.markdown("---")
    
    # Historical price trend
    st.header("📉 6-Month Price Trend")
    
    fig = go.Figure()
    
    for platform in ['Amazon', 'Flipkart', 'Snapdeal', 'BuyHatke']:
        fig.add_trace(go.Scatter(
            x=df['Date'],
            y=df[platform],
            mode='lines',
            name=platform,
            line=dict(width=2)
        ))
    
    fig.update_layout(
        title="Price Trends Over 6 Months",
        xaxis_title="Date",
        yaxis_title="Price (₹)",
        hovermode='x unified',
        height=400,
        template="plotly_white"
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    
    # Price table
    st.subheader("Detailed Price History")
    st.dataframe(df.set_index('Date'), use_container_width=True, height=300)

else:
    st.info("👈 Paste a product URL above and click 'Analyze' to get started!")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: gray; font-size: 12px; margin-top: 50px;">
    <p>💡 Price Checker helps you make smart shopping decisions | Currently using mock data for demonstration</p>
</div>
""", unsafe_allow_html=True)
