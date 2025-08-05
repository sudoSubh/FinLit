import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    """Configuration class for the Financial Literacy Agent"""
    
    # Gemini API Configuration
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    MODEL_NAME = os.getenv("MODEL_NAME", "gemini-1.5-pro")
    MAX_TOKENS = int(os.getenv("MAX_TOKENS", "2048"))
    TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))
    
    # Financial Data Sources
    RBI_API_URL = os.getenv("RBI_API_URL", "https://www.rbi.org.in/Scripts/BS_NSDPDisplay.aspx")
    UPI_GOV_URL = os.getenv("UPI_GOV_URL", "https://www.npci.org.in/what-we-do/upi/product-overview")
    SCAM_ALERT_URL = os.getenv("SCAM_ALERT_URL", "https://www.cybercrime.gov.in/")
    
    # Content Sources
    FINANCIAL_EDUCATION_SOURCES = {
        "rbi": "https://www.rbi.org.in/",
        "niti_aayog": "https://niti.gov.in/",
        "pension_fund": "https://www.npscra.nsdl.co.in/",
        "insurance_regulatory": "https://www.irdai.gov.in/",
        "securities_board": "https://www.sebi.gov.in/",
        "consumer_affairs": "https://consumeraffairs.nic.in/"
    }
    
    # Agent Settings
    MAX_RETRIES = 3
    REQUEST_TIMEOUT = 30
    CACHE_DURATION = 3600  # 1 hour
    
    @classmethod
    def validate_config(cls):
        """Validate that required configuration is present"""
        if not cls.GOOGLE_API_KEY:
            raise ValueError("GOOGLE_API_KEY is required. Please set it in your .env file.")
        return True 