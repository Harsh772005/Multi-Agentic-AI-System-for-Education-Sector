
# scripts/generate_script_gemini.py

import os
import google.generativeai as genai

def init_gemini():
    genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
    model = genai.GenerativeModel("gemini-2.5-flash")
    return model

def generate_narrations(topic, subpoints):
    model = init_gemini()
    narrations = []

    for i, point in enumerate(subpoints):
        prompt = f"""Generate a concise and spoken-style educational narration script.
Topic: {topic}
Subpoint: {point}

Guidelines:
- Keep the narration short and clear (around 30 to 40 words).
- Use simple, friendly, and engaging language.
- It should sound like a human explaining the concept in a video.
- Do NOT give multiple options. Only provide ONE final narration.

Return only the narration script."""

        response = model.generate_content(prompt)
        narration = response.text.strip()
        print(f"\n📝 Subpoint {i+1}: {point}\n🎤 Narration: {narration}\n")
        narrations.append(narration)

    return narrations



def generate_image_prompt(topic, subpoint):
    model = init_gemini()

    prompt = f"""
You are helping prepare image search queries for educational videos.

Topic: {topic}
Subpoint: {subpoint}

Generate a short, specific and visually descriptive search query that will return accurate and educationally useful images from Google Image Search.

Do NOT return explanations, just return the optimized search query.
"""

    response = model.generate_content(prompt)
    return response.text.strip()
