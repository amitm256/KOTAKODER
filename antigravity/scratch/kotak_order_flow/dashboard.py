import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import time
import random # For mocking data
from order_flow_engine import OrderFlowEngine
from config import Config

# Initialize Streamlit Page
st.set_page_config(page_title="Kotak Neo Order Flow Dashboard", layout="wide")
st.title("📈 Kotak Neo Order Flow Analysis")

# Sidebar for Configuration
st.sidebar.header("Settings")
instrument = st.sidebar.text_input("Instrument Token (e.g. Nifty Option Token)", "12345")
exchange_segment = st.sidebar.selectbox("Exchange Segment", ["nse_cm", "nse_fo", "bse_cm", "bse_fo"])
start_stream = st.sidebar.button("Start Live Data Stream")

# We will use Streamlit's session state to hold the OrderFlowEngine and mock data generator
if "engine" not in st.session_state:
    st.session_state.engine = OrderFlowEngine()

# Placeholder for charts
chart_placeholder = st.empty()
footprint_placeholder = st.empty()

def generate_mock_tick():
    """Generates mock tick data for demonstration purposes."""
    last_price = 22000.0 if not st.session_state.engine.ticks else st.session_state.engine.ticks[-1]['price']
    new_price = last_price + random.choice([-5, 0, 5, 10, -10])
    return {
        'timestamp': time.time(),
        'price': new_price,
        'volume': random.randint(50, 500),
        'bid': new_price - 2.5,
        'ask': new_price + 2.5
    }

def draw_charts():
    engine = st.session_state.engine
    
    cvd_df = engine.get_cvd_data()
    fp_df = engine.get_footprint_data()
    
    if cvd_df.empty or fp_df.empty:
        st.warning("Waiting for data...")
        return

    # 1. Price & CVD Chart
    fig1 = go.Figure()
    
    # CVD Line
    fig1.add_trace(go.Scatter(
        x=pd.to_datetime(cvd_df['timestamp'], unit='s'),
        y=cvd_df['cvd'],
        name='Cumulative Volume Delta',
        mode='lines',
        line=dict(color='orange', width=2)
    ))
    
    fig1.update_layout(title="Cumulative Volume Delta (CVD)", height=400, template="plotly_dark")
    
    # 2. Volume Profile / Footprint Chart (Bar chart on Y-axis)
    fig2 = go.Figure()
    
    fig2.add_trace(go.Bar(
        y=fp_df['Price'],
        x=fp_df['Buy Volume'],
        name='Buy Volume',
        orientation='h',
        marker=dict(color='green', opacity=0.7)
    ))
    
    fig2.add_trace(go.Bar(
        y=fp_df['Price'],
        x=-fp_df['Sell Volume'], # Negative for left-side plotting
        name='Sell Volume',
        orientation='h',
        marker=dict(color='red', opacity=0.7)
    ))
    
    fig2.update_layout(
        title="Volume Profile / Footprint",
        barmode='overlay',
        yaxis_title="Price",
        xaxis_title="Volume",
        height=600,
        template="plotly_dark"
    )

    chart_placeholder.plotly_chart(fig1, use_container_width=True)
    footprint_placeholder.plotly_chart(fig2, use_container_width=True)


if start_stream:
    st.sidebar.success(f"Started streaming for {instrument}")
    # Demonstration Loop
    # In a real scenario, this would be hooked up to `KotakNeoClient().subscribe_live_data`
    # Streamlit requires a while loop with a small sleep to update the UI dynamically
    
    for _ in range(100): # Run for a limited time for demo
        # Simulate receiving a new tick from WebSocket
        tick = generate_mock_tick()
        st.session_state.engine.process_tick(tick)
        
        # Redraw charts every few ticks to save CPU
        if _ % 5 == 0:
            draw_charts()
        
        time.sleep(0.5) # Simulate network delay
    
    st.sidebar.info("Demo stream ended.")
else:
    st.info("Click 'Start Live Data Stream' to begin capturing and visualizing order flow.")
