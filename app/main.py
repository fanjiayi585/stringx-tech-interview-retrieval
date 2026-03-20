from fastapi import FastAPI

from app.config import get_settings
from app.models import QuestionRequest, QuestionResponse
from app.service import answer_question


app = FastAPI(title="tech-interview")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/question", response_model=QuestionResponse)
def question(payload: QuestionRequest) -> QuestionResponse:
    return answer_question(payload, get_settings())
