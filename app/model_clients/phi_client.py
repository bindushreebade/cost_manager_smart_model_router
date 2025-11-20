import requests

def phi_call(prompt: str):
    url = "http://localhost:11434/api/generate"
    
    payload = {"model": "phi3", "prompt": prompt}

    response = requests.post(url, json=payload, stream=False)
    text = response.json().get("response")

    cost = 0.000001 * len(prompt)   # super cheap

    return text, cost
