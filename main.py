import os
from gemini_video import generate_legal_video
from dotenv import load_dotenv

load_dotenv()

def main():
    lead_name = "John Doe"
    amount = "5000"
    
    video_path = generate_legal_video(lead_name, amount)
    
    if video_path:
        print(f"Video saved to: {video_path}")
    else:
        print("Video generation completed (or failed).")

if __name__ == "__main__":
    main()
