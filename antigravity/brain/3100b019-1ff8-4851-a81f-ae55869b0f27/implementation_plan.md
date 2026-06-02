# Indian Stock Market Order Flow Application

This document outlines the high-level architecture and implementation plan for building a live order flow (market depth) application for the Indian Stock Market.

## User Review Required

> [!IMPORTANT]
> To proceed, I need some specific information about your setup and goals. Please review the Open Questions section and provide your preferences.

## Open Questions

> [!WARNING]
> Please answer the following before we start coding:
> 1. **Broker API:** Which broker do you have an account with and want to use for API access? (e.g., Fyers, Zerodha Kite Connect, Upstox, Angel One, Alice Blue). *Note: Fyers is often recommended for 50-level depth, while Zerodha is standard but usually limited to 5-level API depth.*
> 2. **Primary Goal:** What is the main purpose of this application?
>    - **Visualization:** A UI (web app) to watch the live order book (DOM)?
>    - **Algorithmic Trading:** A Python script that analyzes the depth to place trades automatically?
>    - **Data Collection:** Logging tick data to a database for backtesting?
> 3. **Tech Stack:** Do you have a preferred language? (Python is highly recommended for backend/algo, but we might need JS/React for a frontend).

## Proposed Architecture (General Approach)

Depending on your answers, the standard architecture typically involves:

### 1. Data Ingestion (Backend)
- A Python script connecting to your chosen broker's **WebSocket API**.
- Subscribing to specific instruments (e.g., Nifty 50 futures, specific stocks).
- Receiving real-time tick and market depth (Level 2/Level 3) data updates.

### 2. Processing / Logic
- Calculating order flow imbalances.
- Identifying large institutional orders (icebergs).
- (Optional) Executing trades via the broker's REST API based on specific order flow setups.

### 3. Visualization (Frontend - Optional)
- A web server (like FastAPI or Flask) to serve the processed data.
- A frontend (HTML/CSS/JS or React) with WebSocket connection to the backend to display the live Depth of Market (DOM) and order flow charts.

## Next Steps

Once you answer the open questions:
1. I will set up the foundational project structure. I suggest creating it in `C:\Users\amitm\.gemini\antigravity\scratch\order_flow_app`.
2. We will implement the authentication and connection to your specific broker.
3. We will set up the WebSocket stream for live market depth.
