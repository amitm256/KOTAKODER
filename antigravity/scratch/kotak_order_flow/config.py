import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    CONSUMER_KEY = os.getenv("KOTAK_CONSUMER_KEY")
    CONSUMER_SECRET = os.getenv("KOTAK_CONSUMER_SECRET")
    MOBILE_NUMBER = os.getenv("KOTAK_MOBILE_NUMBER")
    PASSWORD = os.getenv("KOTAK_PASSWORD")
    NEO_FIN_KEY = os.getenv("KOTAK_NEO_FIN_KEY")
    UCC = os.getenv("KOTAK_UCC")
    MPIN = os.getenv("KOTAK_MPIN")
    TOTP_SECRET = os.getenv("KOTAK_TOTP_SECRET")

    # Ensure all required config is present
    @classmethod
    def validate(cls):
        missing = [key for key, value in vars(cls).items() if not key.startswith("_") and value is None]
        if missing:
            print(f"Warning: Missing environment variables: {', '.join(missing)}")
            return False
        return True
