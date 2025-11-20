from fastapi import FastAPI
from fastapi.responses import RedirectResponse, Response
from app.schemas import PromptRequest
from app.router_logic import call_simple_model, call_medium_model, call_hard_model
from app.router_classifier import classify_prompt
from app.models import save_log

app = FastAPI()

@app.post("/route")
def route_prompt(prompt_request: PromptRequest):
    prompt = prompt_request.prompt

    # classify the difficulty
    difficulty = classify_prompt(prompt)

    if difficulty == "simple":
        result = call_simple_model(prompt)
    elif difficulty == "medium":
        result = call_medium_model(prompt)
    else:
        result = call_hard_model(prompt)

    # Persist a log entry (safe: don't let DB errors break the API)
    try:
        # `model_used` is currently the same as difficulty; cost unknown yet (use 0.0 placeholder)
        save_log(prompt, difficulty, difficulty, 0.0)
    except Exception:
        # swallow DB errors; consider logging to stdout or monitoring in future
        pass

    return {
        "difficulty": difficulty,
        "model_used": difficulty,
        "response": result
    }


@app.get("/doc")
def redirect_docs():
    """Redirect short `/doc` path to FastAPI's Swagger UI at `/docs`."""
    return RedirectResponse(url="/docs")


@app.get("/favicon.ico")
def favicon():
    """Return a tiny inline SVG as the favicon to avoid 404s.

    Browsers accept SVG as a favicon; this avoids needing a static file.
    """
    svg = """
    <svg xmlns='http://www.w3.org/2000/svg' width='16' height='16'>
      <rect width='100%' height='100%' fill='#4F46E5'/>
    </svg>
    """
    return Response(content=svg, media_type="image/svg+xml")
