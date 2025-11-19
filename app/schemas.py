from pydantic import BaseModel

class UserPrompt(BaseModel):
    prompt: str

class ModelResponse(BaseModel):
    response: str
    model_used: str
    cost: float

class PromptRequest(BaseModel):
    prompt: str
