def classify_prompt(prompt: str) -> str:
    """
    Classify the complexity of a prompt into 'simple', 'medium', or 'hard'.
    """
    p = prompt.lower()

    # Keywords for classification
    simple_keywords = [
        "summarize", "define", "what is", "list", "describe briefly", "give example", "explain simply"
    ]
    medium_keywords = [
        "explain", "compare", "analyze", "reason", "discuss", "differentiate", "interpret", "evaluate"
    ]
    hard_keywords = [
        "code", "algorithm", "debug", "implement", "solve", "optimization", "model", "predict", "simulate",
        "develop", "design system", "complex", "mathematical proof"
    ]

    # Simple tasks
    if len(p) < 50 or any(kw in p for kw in simple_keywords):
        return "simple"

    # Hard tasks
    if any(kw in p for kw in hard_keywords):
        return "hard"

    # Medium tasks (default)
    if any(kw in p for kw in medium_keywords):
        return "medium"

    # Default to medium if nothing matches
    return "medium"
