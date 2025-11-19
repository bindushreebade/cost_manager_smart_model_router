import os
from dotenv import load_dotenv
from openai import OpenAI

# Load .env file
load_dotenv()

# Initialize OpenAI client with API key
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def call_simple_model(prompt):
    return "Response from Phi-3 (placeholder)"

def call_medium_model(prompt):
    return "Response from Llama 3 70B (placeholder)"

def call_hard_model(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message["content"]
