import os
from dotenv import load_dotenv

class Config:
    ENV = os.getenv("ENV", "dev")  # default = dev

    # Load correct env file
    env_file = f"environments/{ENV}.env"
    load_dotenv(env_file)

    BASE_URL = os.getenv("BASE_URL")
    USERNAME = os.getenv("SAUCE_USERNAME")
    PASSWORD = os.getenv("SAUCE_PASSWORD")
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"