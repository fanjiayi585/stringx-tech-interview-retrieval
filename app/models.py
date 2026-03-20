from enum import Enum

from pydantic import BaseModel, Field


class Confidence(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    NONE = "none"


class Document(BaseModel):
    id: str = Field(min_length=1)
    text: str = Field(min_length=1)


class QuestionRequest(BaseModel):
    question: str = Field(min_length=1)
    documents: list[Document]
    retrieval_enabled: bool = True


class QuestionResponse(BaseModel):
    answer: str
    citations: list[str] = Field(default_factory=list)
    reasoning: str
    confidence: Confidence
