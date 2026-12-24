from typing import Literal
from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str = Field(min_length=1, max_length=20000)


class ChatRequest(BaseModel):
    messages: list[ChatMessage] = Field(min_length=1, max_length=40)
    mode: Literal["auto", "local", "cloud"] = "auto"
    classification: Literal["public", "internal", "private"] = "private"
    allow_cloud: bool = False
    temperature: float = Field(default=0.2, ge=0.0, le=2.0)

