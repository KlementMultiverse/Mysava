
# Add comprehensive error handling
import logging
import sys
from functools import wraps

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def handle_errors(func):
    """Decorator for error handling"""
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            logger.error(f"Error in {func.__name__}: {e}")
            raise
    return wrapper


import os
import requests
from dotenv import load_dotenv

load_dotenv()

def test_nvidia_tts_endpoints():
    api_key = os.getenv('NVIDIA_API_KEY')
    test_text = "Hello darling, this is Mysava testing her voice."
    
    # Endpoint 1: NGC API
    print("🧪 Testing NGC endpoint...")
    url1 = "https://api.ngc.nvidia.com/v2/predict/nvidia/fastpitch-hifigan-tts"
    headers1 = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    data1 = {"text": test_text}
    
    try:
        response1 = requests.post(url1, headers=headers1, json=data1)
        print(f"NGC Response: {response1.status_code}")
        if response1.status_code != 200:
            print(f"NGC Error: {response1.text}")
    except Exception as e:
        print(f"NGC Exception: {e}")
    
    # Endpoint 2: Integrate API
    print("\n🧪 Testing Integrate API endpoint...")
    url2 = "https://integrate.api.nvidia.com/v1/audio/generations"
    headers2 = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    data2 = {
        "model": "nvidia/fastpitch-hifigan-tts",
        "input": test_text,
        "voice": "ljspeech"
    }
    
    try:
        response2 = requests.post(url2, headers=headers2, json=data2)
        print(f"Integrate Response: {response2.status_code}")
        if response2.status_code != 200:
            print(f"Integrate Error: {response2.text}")
    except Exception as e:
        print(f"Integrate Exception: {e}")
    
    # Endpoint 3: Build API (Most Current)
    print("\n🧪 Testing Build API endpoint...")
    url3 = "https://build.nvidia.com/nvidia/fastpitch-hifigan-tts"
    headers3 = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    data3 = {
        "text": test_text,
        "voice": "ljspeech"
    }
    
    try:
        response3 = requests.post(url3, headers=headers3, json=data3)
        print(f"Build Response: {response3.status_code}")
        if response3.status_code != 200:
            print(f"Build Error: {response3.text}")
    except Exception as e:
        print(f"Build Exception: {e}")

if __name__ == "__main__":
    test_nvidia_tts_endpoints()
