import pandas as pd
import numpy as np

class OrderFlowEngine:
    def __init__(self):
        # We will store tick data here
        # columns: timestamp, price, volume, is_buyer_maker, bid_price, ask_price
        self.ticks = []
        self.cvd = 0
        self.cvd_history = []
        
        # Volume profile dictionary: price_level -> {'buy_vol': 0, 'sell_vol': 0}
        self.volume_profile = {}

    def process_tick(self, tick):
        """
        Process an incoming tick to classify order flow.
        tick format expected (abstracted): 
        {
            'timestamp': float,
            'price': float,
            'volume': int,
            'bid': float,
            'ask': float
        }
        """
        price = tick.get('price', 0)
        vol = tick.get('volume', 0)
        bid = tick.get('bid', 0)
        ask = tick.get('ask', 0)
        
        if price == 0 or vol == 0:
            return
            
        # 1. Categorize Trade (Tick Test / Bid-Ask Test)
        # If trade happened at or above Ask, it's a Buy (Aggressive Buyer).
        # If trade happened at or below Bid, it's a Sell (Aggressive Seller).
        if price >= ask:
            trade_type = 'buy'
        elif price <= bid:
            trade_type = 'sell'
        else:
            # Fallback to tick test (uptick vs downtick)
            if len(self.ticks) > 0 and price > self.ticks[-1]['price']:
                trade_type = 'buy'
            elif len(self.ticks) > 0 and price < self.ticks[-1]['price']:
                trade_type = 'sell'
            else:
                trade_type = 'unknown'

        # 2. Update CVD (Cumulative Volume Delta)
        delta = vol if trade_type == 'buy' else (-vol if trade_type == 'sell' else 0)
        self.cvd += delta
        self.cvd_history.append({'timestamp': tick['timestamp'], 'cvd': self.cvd, 'price': price})
        
        # 3. Update Volume Profile
        price_level = round(price, 2)
        if price_level not in self.volume_profile:
            self.volume_profile[price_level] = {'buy_vol': 0, 'sell_vol': 0}
            
        if trade_type == 'buy':
            self.volume_profile[price_level]['buy_vol'] += vol
        elif trade_type == 'sell':
            self.volume_profile[price_level]['sell_vol'] += vol

        # Save tick
        self.ticks.append({
            'timestamp': tick['timestamp'],
            'price': price,
            'volume': vol,
            'trade_type': trade_type
        })
        
    def get_footprint_data(self):
        """Returns a dataframe suitable for footprint charts."""
        if not self.volume_profile:
            return pd.DataFrame()
            
        df = pd.DataFrame.from_dict(self.volume_profile, orient='index').reset_index()
        df.rename(columns={'index': 'Price', 'buy_vol': 'Buy Volume', 'sell_vol': 'Sell Volume'}, inplace=True)
        df['Total Volume'] = df['Buy Volume'] + df['Sell Volume']
        df['Delta'] = df['Buy Volume'] - df['Sell Volume']
        return df.sort_values(by='Price', ascending=False)
        
    def get_cvd_data(self):
        """Returns CVD history as DataFrame."""
        return pd.DataFrame(self.cvd_history)
