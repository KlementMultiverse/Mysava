import os
import requests
from dotenv import load_dotenv

load_dotenv()

class MysavaRealVoice:
    def __init__(self):
        self.api_key = os.getenv('NVIDIA_API_KEY')
        
    def chat_with_mysava(self, user_message):
        """Mysava's intelligent conversation"""
        url = "https://integrate.api.nvidia.com/v1/chat/completions"
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        data = {
            "model": "meta/llama-3.1-8b-instruct",
            "messages": [
                {
                    "role": "system", 
                    "content": "You are Mysava, an elegant AI influencer with a captivating personality. You're trendy, give amazing advice, and connect with people instantly. Keep responses conversational and engaging, around 100 words."
                },
                {
                    "role": "user", 
                    "content": user_message
                }
            ],
            "temperature": 0.8,
            "max_tokens": 150
        }
        
        try:
            response = requests.post(url, headers=headers, json=data)
            return response.json()['choices'][0]['message']['content']
        except Exception as e:
            return f"Oops! Mysava had a technical moment: {e}"
    
    def speak_to_mysava(self):
        """Interactive conversation with Mysava"""
        print("💫" * 40)
        print("           MYSAVA IS READY TO CHAT!")
        print("💫" * 40)
        print("Type 'bye' to end the conversation\n")
        
        while True:
            user_input = input("🗣️  You: ")
            
            if user_input.lower() in ['bye', 'exit', 'quit']:
                print("\n✨ Mysava: It was wonderful chatting with you! See you soon! ✨")
                break
            
            print("\n🤔 Mysava is thinking...")
            response = self.chat_with_mysava(user_input)
            
            print(f"\n💫 Mysava: {response}\n")
            print("-" * 60)

if __name__ == "__main__":
    mysava = MysavaRealVoice()
    mysava.speak_to_mysava()
