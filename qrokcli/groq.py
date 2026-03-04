import requests
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

class GroqClient:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = 'https://api.groq.com'

    def list_models(self):
        response = requests.get(f'{self.base_url}/models', headers={'Authorization': f'Bearer {self.api_key}'})
        return response.json()

    def run_model(self, model, input):
        response = requests.post(f'{self.base_url}/models/{model}/run', headers={'Authorization': f'Bearer {self.api_key}'}, json={'input': input})
        return response.json()