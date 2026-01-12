# Legal Video Generator

A Python application to generate professional legal notice videos using the Kie.ai (Veo) API.

## Prerequisites

- Python 3.8+
- A valid API Key for Kie.ai / TryVeo3.ai

## Setup

1.  **Clone the repository.**
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Configure Environment:**
    Create a `.env` file in the root directory:
    ```env
    GEMINI_API_KEY=your_api_key_here
    ```

## Usage

Run the main script to generate a video:
```bash
python main.py
```

## Configuration

The generation logic is located in `gemini_video.py`.
- **Model:** Defaults to `veo3` (Standard Quality).
- **Endpoint:** `https://api.kie.ai/api/v1/veo/generate`

## Troubleshooting

- **"Insufficient Credits"**: Your API key lacks the balance required for the configured model. Top up your account.
- **"Access Denied"**: Invalid API Key.
