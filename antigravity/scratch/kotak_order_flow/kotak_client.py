import pyotp
import time
from neo_api_client import NeoAPI
from config import Config

class KotakNeoClient:
    def __init__(self):
        Config.validate()
        self.client = NeoAPI(
            consumer_key=Config.CONSUMER_KEY,
            consumer_secret=Config.CONSUMER_SECRET,
            environment='prod'
        )
        self.is_logged_in = False
        
    def login(self):
        """Logs into Kotak Neo API using TOTP and MPIN."""
        try:
            print("Attempting to login...")
            # Generate TOTP using the secret
            totp_auth = pyotp.TOTP(Config.TOTP_SECRET).now()
            
            # Step 1: Login using TOTP
            self.client.login(
                mobilenum=Config.MOBILE_NUMBER,
                password=Config.PASSWORD
            )
            # Some versions of neo_api_client require different params, 
            # this aligns with standard 2FA
            
            response = self.client.session_2fa(OTP=totp_auth)
            print("2FA Response:", response)
            
            # Step 2: Validate MPIN
            # mpin_response = self.client.totp_validate(mpin=Config.MPIN) # Older API method
            
            self.is_logged_in = True
            print("Login successful!")
            return True
        except Exception as e:
            print(f"Login failed: {e}")
            self.is_logged_in = False
            return False

    def get_market_depth(self, instrument_token, exchange_segment="nse_cm"):
        """Fetches Level 2 Market Depth (Snap Quote) for a given instrument."""
        if not self.is_logged_in:
            return None
            
        try:
            return self.client.quotes(
                instrument_tokens=[{"instrument_token": instrument_token, "exchange_segment": exchange_segment}],
                quote_type="snap"
            )
        except Exception as e:
            print(f"Error fetching market depth: {e}")
            return None
            
    def subscribe_live_data(self, instrument_token, exchange_segment, callback):
        """Subscribes to live tick data."""
        # Using the standard neo_api_client WebSocket approach
        try:
            instrument = [{"instrument_token": instrument_token, "exchange_segment": exchange_segment}]
            
            def on_message(message):
                callback(message)

            def on_error(error_message):
                print(f"WebSocket Error: {error_message}")

            def on_close(message):
                print("WebSocket Connection Closed")

            def on_open(message):
                print("WebSocket Connection Opened. Subscribing...")
                self.client.subscribe(instrument_tokens=instrument, isIndex=False, isDepth=True)

            self.client.on_message = on_message
            self.client.on_error = on_error
            self.client.on_close = on_close
            self.client.on_open = on_open
            
        except Exception as e:
            print(f"Failed to subscribe: {e}")
