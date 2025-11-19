def classify_prompt(prompt: str) -> str:
    if len(prompt) < 40:
        return "simple"

    if "explain" in prompt.lower() or "analyze" in prompt.lower():
        return "hard"

    return "medium"
