from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def llama_call(prompt: str):
    resp = client.chat.completions.create(
        model="llama3-70b-8192",
        messages=[{"role": "user", "content": prompt}]
    )

    text = resp.choices[0].message["content"]
    cost = 0.0003 * len(prompt)   # approx estimate

    return text, cost
