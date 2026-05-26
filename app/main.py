from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from app.pipeline.intent_extractor import extract_intent
from app.pipeline.architecture_generator import generate_architecture

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/generate")
def generate_app(req: dict):
    intent = extract_intent(req["prompt"])
    architecture = generate_architecture(intent)

    return {
        "status": "success",
        "intent": intent,
        "architecture": architecture
    }