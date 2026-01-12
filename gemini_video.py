import os
import requests
import time
import json
from dotenv import load_dotenv

load_dotenv()

def generate_legal_video(lead_name, amount):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("Missing API key.")
        return None

    url = "https://api.kie.ai/api/v1/veo/generate"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    # Veo 3 model configuration
    payload = {
        "model": "veo3", 
        "prompt": f"A cinematic video of indian girl telling about loans. {lead_name} owes ${amount}. displayed on a wooden table, 4k resolution.",
        "aspect_ratio": "16:9",
        "duration": 4
    }

    print(f"Generating video for {lead_name} using Veo...")
    
    try:
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("code") == 200:
                task_id = data.get("data")
                print(f"Task started: {task_id}")
                return poll_status(task_id, api_key)
            else:
                print(f"Failed: {data.get('msg')}")
        else:
            print(f"Error {response.status_code}: {response.text}")
            
    except Exception as e:
        print(f"Request failed: {e}")
        
    return None

def poll_status(task_id, api_key):
    url = f"https://api.kie.ai/api/v1/veo/task?taskId={task_id}"
    headers = {"Authorization": f"Bearer {api_key}"}
    
    print("Waiting for video...")
    for _ in range(30):
        try:
            r = requests.get(url, headers=headers, timeout=10)
            if r.status_code == 200:
                # Handle completion logic here
                print(f"Status check: {r.status_code}")
        except:
             pass
        time.sleep(5)
        
    return None
