import os
import random
from typing import Dict
from typing import Optional

try:
    import openai
except ImportError:
    openai = None

def generate_page_summary(page_data: Dict) -> str:

    api_key = os.getenv("OPENAI_API_KEY")
    
    if api_key and openai:
        try:
            client = openai.OpenAI(api_key=api_key)
            
            prompt = f"""
            Analyze the following LinkedIn Page data and provide a professional executive summary (max 3 sentences).
            Format it as a business insight.
            
            Data:
            Name: {page_data.get('name')}
            Industry: {page_data.get('industry')}
            Description: {page_data.get('description')}
            Followers: {page_data.get('followers_count')}
            Specialities: {', '.join(page_data.get('specialities', []))}
            """
            
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a business analyst."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=150
            )
            
            return response.choices[0].message.content.strip()
            
        except Exception as e:
            print(f"AI Generation failed: {e}")

    name = page_data.get('name', 'The company')
    industry = page_data.get('industry', 'their sector')
    followers = page_data.get('followers_count', 0)
    
    adjectives = ["leading", "innovative", "prominent", "growing", "established"]
    adj = random.choice(adjectives)
    
    return (
        f"{name} is a {adj} player in the {industry} industry with a robust community of {followers:,} followers. "
        f"They specialize in delivering high-quality solutions and have established a strong market presence. "
        f"Their focus on innovation drives their continued growth and engagement."
    )
