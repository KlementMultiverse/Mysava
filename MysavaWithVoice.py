import os
import requests
import subprocess
import tempfile
from dotenv import load_dotenv

load_dotenv()

class MysavaRealVoice:
    def __init__(self):
        self.nvidia_api_key = os.getenv('NVIDIA_API_KEY')
        self.elevenlabs_api_key = os.getenv('ELEVENLABS_API_KEY')
        
    def chat_with_mysava(self, user_message):
        url = "https://integrate.api.nvidia.com/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.nvidia_api_key}",
            "Content-Type": "application/json"
        }
        data = {
            "model": "meta/llama-3.1-8b-instruct",
            "messages": [
                {"role": "system", "content": "You are Mysava, an elegant AI influencer. Keep responses under 100 words."},
                {"role": "user", "content": user_message}
            ],
            "temperature": 0.8,
            "max_tokens": 120
        }
        try:
            response = requests.post(url, headers=headers, json=data)
            return response.json()['choices'][0]['message']['content']
        except Exception as e:
            return f"Technical difficulties: {e}"
    
    def mysava_speaks(self, text):
        """High-quality TTS using ElevenLabs"""
        url = "https://api.elevenlabs.io/v1/text-to-speech/21m00Tcm4TlvDq8ikWAM"
        headers = {
            "Accept": "audio/mpeg",
            "Content-Type": "application/json",
            "xi-api-key": self.elevenlabs_api_key
        }
        data = {
            "text": text,
            "voice_settings": {
                "stability": 0.5,
                "similarity_boost": 0.75
            }
        }
        
        try:
            response = requests.post(url, headers=headers, json=data)
            if response.status_code == 200:
                with tempfile.NamedTemporaryFile(suffix='.mp3', delete=False) as tmp_file:
                    tmp_file.write(response.content)
                    audio_file = tmp_file.name
                
                print("Mysava speaks with premium voice...")
                subprocess.run(['mpg321', audio_file], 
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                os.unlink(audio_file)
                return True
            return False
        except Exception as e:
            print(f"Voice error: {e}")
            return False
    
    def voice_chat(self):
        print("MYSAVA WITH PREMIUM ELEVENLABS VOICE!")
        while True:
            user_input = input("You: ").strip()
            if user_input.lower() in ['bye', 'exit']:
                farewell = "Au revoir, darling!"
                print(f"Mysava: {farewell}")
                self.mysava_speaks(farewell)
                break
            response = self.chat_with_mysava(user_input)
            print(f"Mysava: {response}")
            self.mysava_speaks(response)

if __name__ == "__main__":
    mysava = MysavaRealVoice()
    mysava.voice_chat()
