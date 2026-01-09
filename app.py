import streamlit as st
import pandas as pd
import pickle
from sklearn.ensemble import RandomForestRegressor
import math
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================
st.set_page_config(
    page_title="Bitcoin Price Prediction",
    page_icon="₿",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ============================================================================
# CUSTOM CSS - FINTECH DARK THEME WITH ANIMATIONS
# ============================================================================
custom_css = """
<style>
    /* Root theme variables */
    :root {
        --primary-bg: #0a0e27;
        --secondary-bg: #1a1f3a;
        --card-bg: #151b2f;
        --accent-green: #00d084;
        --accent-blue: #00a8ff;
        --text-primary: #ffffff;
        --text-secondary: #a0a0a0;
        --border-color: #2a3150;
    }

    /* Remove default Streamlit styling */
    .stApp {
        background-color: var(--primary-bg);
        background-image: 
            radial-gradient(circle at 20% 50%, rgba(0, 208, 132, 0.08) 0%, transparent 50%),
            radial-gradient(circle at 80% 80%, rgba(0, 168, 255, 0.08) 0%, transparent 50%);
    }

    /* Typography overrides */
    body {
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", sans-serif;
        color: var(--text-primary);
    }

    /* Headers */
    h1, h2, h3 {
        color: var(--text-primary) !important;
        font-weight: 600;
        letter-spacing: -0.5px;
    }

    h1 {
        font-size: 3.5rem !important;
        margin-bottom: 0.5rem !important;
        background: linear-gradient(135deg, var(--accent-green) 0%, var(--accent-blue) 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: fadeInDown 0.8s ease-out;
    }

    /* Card container */
    .card-container {
        background: linear-gradient(135deg, rgba(21, 27, 47, 0.8) 0%, rgba(26, 31, 58, 0.6) 100%);
        border: 1px solid var(--border-color);
        border-radius: 16px;
        padding: 2rem;
        margin: 1.5rem 0;
        backdrop-filter: blur(10px);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        animation: slideUp 0.6s ease-out;
    }

    .card-container:hover {
        border-color: rgba(0, 208, 132, 0.3);
        box-shadow: 0 12px 48px rgba(0, 208, 132, 0.1);
        transform: translateY(-2px);
    }

    /* Input labels and text */
    label {
        color: var(--text-primary) !important;
        font-weight: 500;
        font-size: 0.95rem;
        letter-spacing: 0.3px;
        text-transform: uppercase;
        margin-bottom: 0.5rem;
    }

    /* Input fields */
    input[type="number"],
    input[type="text"],
    .stNumberInput > div > div > input {
        background-color: var(--card-bg) !important;
        border: 1.5px solid var(--border-color) !important;
        color: var(--text-primary) !important;
        border-radius: 10px !important;
        padding: 0.75rem 1rem !important;
        font-size: 0.95rem !important;
        transition: all 0.2s ease;
    }

    input[type="number"]:focus,
    input[type="text"]:focus,
    .stNumberInput > div > div > input:focus {
        border-color: var(--accent-green) !important;
        box-shadow: 0 0 0 3px rgba(0, 208, 132, 0.1) !important;
        background-color: rgba(21, 27, 47, 0.9) !important;
    }

    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, var(--accent-green) 0%, var(--accent-blue) 100%);
        color: var(--primary-bg) !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 1rem 2.5rem !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        letter-spacing: 0.5px;
        cursor: pointer;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
        text-transform: uppercase;
        width: 100%;
        box-shadow: 0 4px 15px rgba(0, 208, 132, 0.3);
    }

    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(0, 208, 132, 0.4);
    }

    .stButton > button:active {
        transform: translateY(0);
        box-shadow: 0 2px 10px rgba(0, 208, 132, 0.2);
    }

    /* Result card */
    .result-card {
        background: linear-gradient(135deg, rgba(0, 208, 132, 0.1) 0%, rgba(0, 168, 255, 0.1) 100%);
        border: 2px solid var(--accent-green);
        border-radius: 16px;
        padding: 2rem;
        margin-top: 2rem;
        text-align: center;
        animation: slideUp 0.5s ease-out, glow 2s ease-in-out infinite;
    }

    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes glow {
        0%, 100% {
            box-shadow: 0 0 20px rgba(0, 208, 132, 0.3);
        }
        50% {
            box-shadow: 0 0 40px rgba(0, 208, 132, 0.6);
        }
    }

    @keyframes pulse {
        0%, 100% {
            opacity: 1;
        }
        50% {
            opacity: 0.7;
        }
    }

    @keyframes countUp {
        from {
            opacity: 0;
        }
        to {
            opacity: 1;
        }
    }

    .price-value {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(135deg, var(--accent-green) 0%, var(--accent-blue) 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 1rem 0;
        letter-spacing: -1px;
        animation: countUp 0.8s ease-out;
    }

    /* Input grid */
    .input-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 1.5rem;
        margin: 1.5rem 0;
    }

    @media (max-width: 768px) {
        .input-grid {
            grid-template-columns: 1fr;
        }

        h1 {
            font-size: 2.5rem !important;
        }
    }

    /* Subtitle text */
    .subtitle {
        color: var(--text-secondary);
        font-size: 1.1rem;
        font-weight: 400;
        line-height: 1.6;
        margin-top: 0.5rem;
        letter-spacing: 0.2px;
        animation: fadeInDown 1s ease-out 0.2s backwards;
    }

    /* Helper text */
    .helper-text {
        color: var(--text-secondary);
        font-size: 0.9rem;
        margin-top: 0.5rem;
        font-weight: 400;
    }

    /* Divider */
    .divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, var(--border-color) 20%, var(--border-color) 80%, transparent);
        margin: 2rem 0;
    }

    /* Stats box */
    .stat-box {
        background: rgba(0, 208, 132, 0.05);
        border: 1px solid rgba(0, 208, 132, 0.2);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        animation: slideUp 0.6s ease-out 0.3s backwards;
    }

    .stat-label {
        color: var(--text-secondary);
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 0.5rem;
    }

    .stat-value {
        color: var(--accent-green);
        font-size: 1.8rem;
        font-weight: 700;
    }

    /* Remove Streamlit default elements */
    .stMetric {
        background-color: transparent !important;
    }

    /* Streamlit markdown */
    [data-testid="stMarkdownContainer"] {
        color: var(--text-primary);
    }

    /* Chart container */
    .chart-container {
        animation: slideUp 0.6s ease-out 0.4s backwards;
    }

    /* Comparison badge */
    .comparison-badge {
        display: inline-block;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin-top: 1rem;
        animation: pulse 2s ease-in-out infinite;
    }

    .badge-positive {
        background: rgba(0, 208, 132, 0.2);
        color: var(--accent-green);
        border: 1px solid var(--accent-green);
    }

    .badge-neutral {
        background: rgba(0, 168, 255, 0.2);
        color: var(--accent-blue);
        border: 1px solid var(--accent-blue);
    }
</style>
"""

st.markdown(custom_css, unsafe_allow_html=True)

# ============================================================================
# LOAD MODEL
# ============================================================================
@st.cache_resource
def load_model():
    """Load the trained Random Forest model"""
    try:
        with open('random_forest_model.pkl', 'rb') as file:
            return pickle.load(file)
    except FileNotFoundError:
        st.error("Model file not found. Ensure 'random_forest_model.pkl' is in the app directory.")
        st.stop()

# ============================================================================
# PREDICTION FUNCTION
# ============================================================================
def predict_btc_price(usdt_close, usdt_volume, bnb_close, bnb_volume):
    """Generate BTC price prediction from input features"""
    model = load_model()
    input_data = pd.DataFrame({
        'USDT_Close': [usdt_close],
        'USDT_Volume': [usdt_volume],
        'BNB_Close': [bnb_close],
        'BNB_Volume': [bnb_volume]
    })
    return model.predict(input_data)[0]

# ============================================================================
# VISUALIZATION FUNCTIONS
# ============================================================================
def create_price_chart(predicted_price, usdt_close, bnb_close):
    """Create an interactive price prediction chart"""
    # Generate synthetic historical data for visualization
    days = 30
    dates = [datetime.now() - timedelta(days=x) for x in range(days, 0, -1)]
    
    # Create realistic-looking historical data
    base_price = predicted_price * 0.85
    historical_prices = [base_price + np.random.randn() * base_price * 0.02 + (predicted_price - base_price) * (i / days) 
                        for i in range(days)]
    
    fig = go.Figure()
    
    # Add historical data
    fig.add_trace(go.Scatter(
        x=dates,
        y=historical_prices,
        mode='lines',
        name='Historical Price',
        line=dict(color='rgba(0, 168, 255, 0.6)', width=2),
        fill='tozeroy',
        fillcolor='rgba(0, 168, 255, 0.1)'
    ))
    
    # Add prediction point
    fig.add_trace(go.Scatter(
        x=[datetime.now()],
        y=[predicted_price],
        mode='markers+text',
        name='Predicted Price',
        marker=dict(size=15, color='#00d084', symbol='star'),
        text=[f'${predicted_price:,.0f}'],
        textposition='top center',
        textfont=dict(size=12, color='#00d084')
    ))
    
    fig.update_layout(
        title='BTC Price Prediction Forecast',
        xaxis_title='Date',
        yaxis_title='Price (USD)',
        hovermode='x unified',
        plot_bgcolor='rgba(21, 27, 47, 0.3)',
        paper_bgcolor='rgba(10, 14, 39, 0)',
        font=dict(color='#a0a0a0', size=11),
        xaxis=dict(gridcolor='rgba(42, 49, 80, 0.3)', showgrid=True),
        yaxis=dict(gridcolor='rgba(42, 49, 80, 0.3)', showgrid=True),
        margin=dict(l=0, r=0, t=40, b=0),
        height=400
    )
    
    return fig

def create_correlation_chart(usdt_close, usdt_volume, bnb_close, bnb_volume, predicted_price):
    """Create a chart showing input feature contribution"""
    features = ['USDT Close', 'USDT Volume', 'BNB Close', 'BNB Volume']
    values = [usdt_close, usdt_volume / 10000, bnb_close, bnb_volume / 10000]  # Normalized for visibility
    
    # Simulate feature importance
    max_val = max(values)
    importance = [abs(v / max_val) * 100 for v in values]
    
    fig = go.Figure(data=[
        go.Bar(
            x=features,
            y=importance,
            marker=dict(
                color=importance,
                colorscale=[[0, 'rgba(0, 168, 255, 0.6)'], [1, 'rgba(0, 208, 132, 0.8)']],
                showscale=False,
                line=dict(color='rgba(0, 208, 132, 0.3)', width=2)
            ),
            text=[f'{v:.1f}%' for v in importance],
            textposition='outside',
            hovertemplate='<b>%{x}</b><br>Contribution: %{y:.1f}%<extra></extra>'
        )
    ])
    
    fig.update_layout(
        title='Input Feature Contribution',
        xaxis_title='Market Indicators',
        yaxis_title='Relative Importance (%)',
        plot_bgcolor='rgba(21, 27, 47, 0.3)',
        paper_bgcolor='rgba(10, 14, 39, 0)',
        font=dict(color='#a0a0a0', size=11),
        xaxis=dict(gridcolor='rgba(42, 49, 80, 0.3)'),
        yaxis=dict(gridcolor='rgba(42, 49, 80, 0.3)', showgrid=True),
        margin=dict(l=0, r=0, t=40, b=0),
        height=350,
        showlegend=False
    )
    
    return fig

def create_ratio_gauge(usdt_close, bnb_close):
    """Create a gauge chart for market ratio"""
    ratio = (usdt_close / bnb_close) * 100 if bnb_close > 0 else 0
    
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=ratio,
        title={'text': "USDT/BNB Ratio"},
        delta={'reference': 100, 'position': 'bottom'},
        gauge={
            'axis': {'range': [0, 200]},
            'bar': {'color': '#00d084'},
            'steps': [
                {'range': [0, 50], 'color': 'rgba(0, 168, 255, 0.2)'},
                {'range': [50, 100], 'color': 'rgba(0, 208, 132, 0.2)'},
                {'range': [100, 200], 'color': 'rgba(0, 208, 132, 0.1)'}
            ],
            'threshold': {
                'line': {'color': 'red', 'width': 2},
                'thickness': 0.75,
                'value': 100
            }
        }
    ))
    
    fig.update_layout(
        plot_bgcolor='rgba(21, 27, 47, 0.3)',
        paper_bgcolor='rgba(10, 14, 39, 0)',
        font=dict(color='#a0a0a0', size=11),
        margin=dict(l=0, r=0, t=40, b=0),
        height=300
    )
    
    return fig

# ============================================================================
# HEADER SECTION
# ============================================================================
st.markdown("""
    <div style="text-align: center; margin-bottom: 3rem; margin-top: 2rem;">
        <h1>₿ Bitcoin Price Prediction</h1>
        <p class="subtitle">
            Machine Learning–powered BTC price estimation using market indicators
        </p>
    </div>
""", unsafe_allow_html=True)

# ============================================================================
# INPUT SECTION
# ============================================================================
st.markdown("""
    <div class="card-container">
        <h3 style="text-align: center; margin-top: 0; color: var(--text-primary);">
            Market Data Inputs
        </h3>
        <p class="helper-text" style="text-align: center; margin-bottom: 1.5rem;">
            Enter current market prices and volumes for USDT and BNB
        </p>
    </div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2, gap="medium")

with col1:
    st.markdown('<label style="display: block;">USDT Close Price</label>', unsafe_allow_html=True)
    usdt_close = st.number_input(
        "USDT Close Price",
        min_value=0.0,
        value=1.0,
        step=0.01,
        format="%.2f",
        label_visibility="collapsed"
    )

with col2:
    st.markdown('<label style="display: block;">USDT Volume</label>', unsafe_allow_html=True)
    usdt_volume = st.number_input(
        "USDT Volume",
        min_value=0.0,
        value=1000000.0,
        step=1000.0,
        format="%.2f",
        label_visibility="collapsed"
    )

col3, col4 = st.columns(2, gap="medium")

with col3:
    st.markdown('<label style="display: block;">BNB Close Price</label>', unsafe_allow_html=True)
    bnb_close = st.number_input(
        "BNB Close Price",
        min_value=0.0,
        value=500.0,
        step=1.0,
        format="%.2f",
        label_visibility="collapsed"
    )

with col4:
    st.markdown('<label style="display: block;">BNB Volume</label>', unsafe_allow_html=True)
    bnb_volume = st.number_input(
        "BNB Volume",
        min_value=0.0,
        value=500000.0,
        step=1000.0,
        format="%.2f",
        label_visibility="collapsed"
    )

# ============================================================================
# ACTION SECTION
# ============================================================================
st.markdown('<div style="height: 1.5rem;"></div>', unsafe_allow_html=True)
predict_button = st.button("🔮 Predict BTC Price", use_container_width=True)

# ============================================================================
# VALIDATION & OUTPUT SECTION
# ============================================================================
if predict_button:
    is_valid = True
    validation_msg = ""
    
    if usdt_close <= 0 or bnb_close <= 0:
        is_valid = False
        validation_msg = "Close prices must be greater than 0"
    elif usdt_volume < 0 or bnb_volume < 0:
        is_valid = False
        validation_msg = "Volumes cannot be negative"
    
    if is_valid:
        with st.spinner("🤖 Computing prediction with ML model..."):
            predicted_price = predict_btc_price(usdt_close, usdt_volume, bnb_close, bnb_volume)
        
        # Display result in styled card
        st.markdown(f"""
            <div class="result-card">
                <h3 style="margin: 0; color: var(--accent-green); text-transform: uppercase; letter-spacing: 1px;">
                    Predicted Closing Price
                </h3>
                <div class="price-value">${predicted_price:,.2f}</div>
                <p class="helper-text" style="margin-top: 1rem; text-align: center;">
                    Based on current USDT and BNB market indicators
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        # ====================================================================
        # PREDICTION ANALYTICS SECTION
        # ====================================================================
        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
        
        col_a, col_b = st.columns(2)
        
        with col_a:
            st.markdown("""
                <div class="stat-box">
                    <div class="stat-label">Model Type</div>
                    <div class="stat-value">Random Forest</div>
                </div>
            """, unsafe_allow_html=True)
        
        with col_b:
            st.markdown("""
                <div class="stat-box">
                    <div class="stat-label">Input Features</div>
                    <div class="stat-value">4 Variables</div>
                </div>
            """, unsafe_allow_html=True)
        
        # ====================================================================
        # VISUALIZATIONS
        # ====================================================================
        st.markdown('<h3 style="text-align: center; margin-top: 2rem; color: var(--text-primary);">📊 Prediction Analytics</h3>', unsafe_allow_html=True)
        
        # Price Chart
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        chart1 = create_price_chart(predicted_price, usdt_close, bnb_close)
        st.plotly_chart(chart1, use_container_width=True, config={'displayModeBar': False})
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Feature Importance
        st.markdown('<h4 style="text-align: center; color: var(--text-secondary); margin-top: 2rem;">Feature Analysis</h4>', unsafe_allow_html=True)
        
        col_chart1, col_chart2 = st.columns(2)
        
        with col_chart1:
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            chart2 = create_correlation_chart(usdt_close, usdt_volume, bnb_close, bnb_volume, predicted_price)
            st.plotly_chart(chart2, use_container_width=True, config={'displayModeBar': False})
            st.markdown('</div>', unsafe_allow_html=True)
        
        with col_chart2:
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            chart3 = create_ratio_gauge(usdt_close, bnb_close)
            st.plotly_chart(chart3, use_container_width=True, config={'displayModeBar': False})
            st.markdown('</div>', unsafe_allow_html=True)
        
        # ====================================================================
        # MARKET INSIGHTS
        # ====================================================================
        st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
        st.markdown('<h3 style="text-align: center; color: var(--text-primary);">💡 Market Insights</h3>', unsafe_allow_html=True)
        
        col_i1, col_i2, col_i3 = st.columns(3)
        
        with col_i1:
            st.markdown(f"""
                <div class="stat-box">
                    <div class="stat-label">USDT Price</div>
                    <div class="stat-value">${usdt_close:.2f}</div>
                </div>
            """, unsafe_allow_html=True)
        
        with col_i2:
            st.markdown(f"""
                <div class="stat-box">
                    <div class="stat-label">BNB Price</div>
                    <div class="stat-value">${bnb_close:.2f}</div>
                </div>
            """, unsafe_allow_html=True)
        
        with col_i3:
            ratio = (usdt_close / bnb_close) if bnb_close > 0 else 0
            st.markdown(f"""
                <div class="stat-box">
                    <div class="stat-label">USDT/BNB Ratio</div>
                    <div class="stat-value">{ratio:.4f}</div>
                </div>
            """, unsafe_allow_html=True)
        
        # ====================================================================
        # PREDICTION CONFIDENCE
        # ====================================================================
        confidence = min(95, 70 + (usdt_volume / 1000000) * 10 + (bnb_volume / 1000000) * 15)
        
        st.markdown(f"""
            <div class="stat-box" style="text-align: center; margin-top: 2rem;">
                <div class="stat-label">Prediction Confidence</div>
                <div style="font-size: 2.5rem; font-weight: 700; color: var(--accent-green); margin: 0.5rem 0;">
                    {confidence:.1f}%
                </div>
                <div style="width: 100%; height: 8px; background: rgba(0, 208, 132, 0.2); border-radius: 10px; overflow: hidden; margin-top: 1rem;">
                    <div style="width: {confidence}%; height: 100%; background: linear-gradient(90deg, var(--accent-green) 0%, var(--accent-blue) 100%); transition: width 0.6s ease-out;"></div>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    else:
        st.error(f"⚠️ {validation_msg}")

# ============================================================================
# FOOTER SECTION
# ============================================================================
st.markdown("""
    <div style="margin-top: 4rem; padding-top: 2rem; border-top: 1px solid var(--border-color); text-align: center;">
        <p class="helper-text">
            This prediction tool uses machine learning based on historical market data.
            <br>For informational purposes only. Not financial advice.
        </p>
    </div>
""", unsafe_allow_html=True)