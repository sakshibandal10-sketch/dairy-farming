import os
import requests
from app.core.logger import setup_logger

logger = setup_logger("AIAdapter")

class AIEngineAdapter:
    def __init__(self):
        self.base_url = os.getenv("AI_ENGINE_URL", "http://ai_engine:5001")

    def call_feed_analysis(self, file_bytes, filename):
        try:
            files = {"file": (filename, file_bytes)}
            response = requests.post(f"{self.base_url}/analyze-feed", files=files)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Error communicating with AI Engine (Feed Analysis): {e}")
            raise Exception("AI Engine service unavailable for feed assessment.")

    def call_disease_prediction(self, payload: dict):
        try:
            response = requests.post(f"{self.base_url}/predict-disease", json=payload)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Error communicating with AI Engine (Disease Prediction): {e}")
            raise Exception("AI Engine service unavailable for disease prediction.")

    def call_yield_optimization(self, payload: dict):
        try:
            response = requests.post(f"{self.base_url}/optimize-yield", json=payload)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            logger.error(f"Error communicating with AI Engine (Yield Optimization): {e}")
            raise Exception("AI Engine service unavailable for yield optimization.")