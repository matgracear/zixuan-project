# chatbot.py
import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()
HF_TOKEN = os.getenv("HUGGINGFACE_API_KEY")  # Your HuggingFace API token

def format_news_with_ai(news_text, topic="general"):
    """
    Summarize news text using HuggingFace Router API.
    Returns a conversational summary.
    """
    if not news_text.strip():
        return "No news content available to summarize."

    model = "facebook/bart-large-cnn"
    API_URL = f"https://router.huggingface.co/hf-inference/models/{model}"

    headers = {
        "Authorization": f"Bearer {HF_TOKEN}",
        "Content-Type": "application/json"
    }

    prompt = f"""
Summarize the following news about {topic} in a conversational style:
{news_text}
"""

    payload = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 200
        }
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=30)
        response.raise_for_status()
        result = response.json()

        # Some models return a list with 'summary_text'
        if isinstance(result, list) and len(result) > 0:
            if "summary_text" in result[0]:
                return result[0]["summary_text"]
            if "generated_text" in result[0]:
                return result[0]["generated_text"]

        # Sometimes result is a dict with 'generated_text'
        if isinstance(result, dict) and "generated_text" in result:
            return result["generated_text"]

        return f"Unexpected model response: {result}"

    except json.JSONDecodeError:
        return "Error: Model returned invalid JSON (empty or HTML response)."
    except requests.exceptions.HTTPError as e:
        return f"HTTP error contacting model: {e} - {response.text}"
    except Exception as e:
        return f"Error contacting model: {e}"




