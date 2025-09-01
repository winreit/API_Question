import pytest
from fastapi import status
from app.main import app
from app.schemas import QuestionCreate
from app.crud import create_question


@pytest.mark.asyncio
async def test_create_question(async_db):
    question_data = QuestionCreate(text="Test question?")
    question = await create_question(async_db, question_data)

    assert question.id is not None
    assert question.text == "Test question?"


@pytest.mark.asyncio
async def test_get_questions(async_client):
    response = await async_client.get("/questions/")
    assert response.status_code == status.HTTP_200_OK
    assert "questions" in response.json()