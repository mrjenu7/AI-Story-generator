import requests

API_URL = "https://openrouter.ai/api/v1/chat/completions"
API_KEY = ""

def generate_story(genre, characters, idea):

    prompt = f"""
You are a creative storyteller.

Genre: {genre}
Characters: {characters}
Story Idea: {idea}

Write an engaging story with:
- Strong opening
- Interesting plot
- Clear ending

Keep it creative and easy to read.
"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "openai/gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}]
    }

    response = requests.post(API_URL, headers=headers, json=payload)
    result = response.json()

    return result["choices"][0]["message"]["content"]