# Kotak Neo Order Flow System Setup & Walkthrough

The order flow feature for Kotak Neo is fully built. We have created a robust Python-based system that processes live tick data to calculate order flow metrics and displays them dynamically in a Streamlit dashboard.

## Codebase Structure
The project is located at: `[kotak_order_flow](file:///C:/Users/amitm/.gemini/antigravity/scratch/kotak_order_flow)`

1. **[config.py](file:///C:/Users/amitm/.gemini/antigravity/scratch/kotak_order_flow/config.py)**: Loads API credentials safely from a `.env` file.
2. **[kotak_client.py](file:///C:/Users/amitm/.gemini/antigravity/scratch/kotak_order_flow/kotak_client.py)**: Handles login (using Time-based OTP for seamless automation) and WebSocket connections via `neo_api_client`.
3. **[order_flow_engine.py](file:///C:/Users/amitm/.gemini/antigravity/scratch/kotak_order_flow/order_flow_engine.py)**: The core engine. It parses each tick, classifies the volume into 'Buy' (Ask hit) or 'Sell' (Bid hit), and maintains the **Cumulative Volume Delta (CVD)** and the **Volume Profile**.
4. **[dashboard.py](file:///C:/Users/amitm/.gemini/antigravity/scratch/kotak_order_flow/dashboard.py)**: The frontend. It uses Streamlit and Plotly to display real-time interactive footprint charts and CVD charts.

## How to Run It

### Step 1: Install Dependencies
Open your PowerShell/Terminal, navigate to the project directory, and install the required packages:
```powershell
cd C:\Users\amitm\.gemini\antigravity\scratch\kotak_order_flow
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

### Step 2: Configure API Keys
1. Copy the `.env.example` file and rename it to `.env`:
   ```powershell
   copy .env.example .env
   ```
2. Open the `.env` file and paste in your actual Kotak Neo API keys (Consumer Key, Secret, TOTP secret, etc.).

> [!CAUTION]
> Do not commit your `.env` file to GitHub or share it anywhere. It contains your live trading credentials!

### Step 3: Run the Dashboard
Start the Streamlit web dashboard:
```powershell
streamlit run dashboard.py
```
This will open a new tab in your web browser showing the Kotak Neo Order Flow Analysis UI. 

### Features Included
- **Mock Data Engine**: I have included a mock data generator in the dashboard. If you click **Start Live Data Stream** before wiring up your live WebSocket credentials, you can immediately see how the CVD lines and Volume Profile footprint bars animate dynamically!
- **Tick Test Classification**: Precise logic to determine aggressive buyers vs. aggressive sellers.
- **Plotly Integration**: High-performance, dark-themed interactive charts.
