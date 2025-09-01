from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional
from .answer import Answer


class QuestionBase(BaseModel):
    text: str = Field(..., min_length=1, max_length=1000)


class QuestionCreate(QuestionBase):
    pass


class Question(QuestionBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


# Добавьте класс QuestionList
class QuestionList(BaseModel):
    questions: List[Question]

    class Config:
        from_attributes = True