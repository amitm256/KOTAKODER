# Order Flow Feature for Indian Stock Market (Kotak Neo)

The goal is to build a fully functional Order Flow Analysis and Trading tool for the Indian stock market indices (Nifty, BankNifty, FinNifty), leveraging the **Kotak Neo API**.

## User Review Required

> [!IMPORTANT]
> Since order flow features can vary greatly in scope, please review the proposed architecture below. 
> To run this, you will need your Kotak Neo API credentials (`consumer_key`, `consumer_secret`, `mobile_number`, `password`, `neo_fin_key`, etc.) ready for environment variables. **Please do not share these credentials directly in the chat for security reasons.**

## Open Questions

> [!WARNING]
> Please clarify the following so we can tailor the system to your exact needs:
> 1. **Existing Code:** Do you already have some code written for this, or are we starting completely from scratch? (If you have code, please share its folder path).
> 2. **Visualization Preference:** For displaying the Order Flow (Footprint charts, Cumulative Delta), I recommend building a Python web dashboard using **Streamlit** or **Dash**. Or would you prefer a more complex web app (e.g., Next.js/React)?
> 3. **Key Features:** Which specific order flow metrics are most important to you? 
>    - Footprint / Number Bar Charts
>    - Cumulative Volume Delta (CVD)
>    - Volume Profile (Value Area High/Low, POC)
>    - Level 2 Market Depth imbalances

## Proposed Changes

Assuming a Python-based project from scratch, here is the architecture we will build:

### 1. Core Data & Trading Module
- **Kotak Neo API Integration**: We will use the `neo_api_client` Python SDK to handle secure authentication (using TOTP and MPIN).
- **WebSocket Data Stream**: Connect to Kotak Neo's live data feed to capture real-time order book (Level 2 depth) and trade ticks. This is crucial for accurate order flow analysis.
- **Execution Module**: Helper functions to quickly place, modify, and cancel orders in Nifty/BankNifty options or futures.

### 2. Order Flow Analytical Engine
- **Tick Analysis**: Categorize incoming trades as 'Buy' or 'Sell' volume by comparing the traded price against the bid/ask spread.
- **Metric Calculations**:
  - Calculate Cumulative Volume Delta (CVD) to measure buying vs selling pressure.
  - Aggregate volume at specific price levels to build Footprint data and Volume Profiles.

### 3. Frontend Dashboard
- Build a real-time web interface (using Streamlit or a custom web framework) to visualize:
  - The live price chart with volume footprint overlay.
  - The CVD line chart.
  - A control panel to select the trading instrument (e.g., Nifty Options, BankNifty Futures) and easily trigger buy/sell orders.

## Verification Plan

### Automated Tests
- Create tests for the order flow engine using mock tick data to ensure CVD and volume profile calculations are mathematically accurate.
- Test the Kotak Neo authentication flow.

### Manual Verification
- We will run the application locally in paper-trading/monitoring mode during market hours.
- Verify that real-time data streams correctly and visually matches standard charting platforms.
- Test the execution logic with simulated or very small quantity orders (if live).
