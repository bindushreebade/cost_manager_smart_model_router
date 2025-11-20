import os
from dotenv import load_dotenv
from openai import OpenAI
from groq import Groq
import requests

load_dotenv()


def call_simple_model(prompt):
    """Call local Phi-like service if available (avoids HF API incompatibilities).

    Falls back to raising exceptions if the local service is unreachable so caller
    can handle it.
    """
    url = os.getenv("PHI_LOCAL_URL", "http://localhost:11434/api/generate")
    payload = {"model": "phi3", "prompt": prompt}
    resp = requests.post(url, json=payload, timeout=10)
    resp.raise_for_status()

    # Prefer JSON when it's valid; fall back to plain text if JSON parsing fails.
    text = None
    content_type = resp.headers.get("Content-Type", "")
    if "application/json" in content_type:
        try:
            data = resp.json()
        except Exception:
            data = None
    else:
        # Try to parse JSON, but don't crash on malformed output.
        try:
            data = resp.json()
        except Exception:
            data = None

    if data:
        # Try common response keys used in this repo
        text = data.get("response") or data.get("generated_text") or data.get("text")

    if not text:
        # Fallback: try to extract a JSON object from the text body, otherwise use raw text.
        body = resp.text
        # Attempt to find a JSON object in the body (best-effort)
        try:
            import json, re

            m = re.search(r"\{.*\}", body, re.S)
            if m:
                try:
                    j = json.loads(m.group(0))
                    text = j.get("response") or j.get("generated_text") or j.get("text")
                except Exception:
                    text = None
        except Exception:
            text = None

    # Final fallback: use the raw response text
    if not text:
        text = resp.text.strip()

    if not text:
        raise RuntimeError(f"Unable to extract text from Phi response; raw body: {resp.text}")

    return text

def call_medium_model(prompt):
    client = Groq(api_key=os.getenv("GROQ_KEY"))
    response = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message["content"]

def call_hard_model(prompt):
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message["content"]
