import os

class Config:
    BASE_URL = os.getenv("BASE_URL", "https://demoqa.com")
    TIMEOUT = 10000
