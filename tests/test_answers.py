import pytest
from fastapi import status
from app.schemas import AnswerCreate, QuestionCreate
from app.crud import create_question, create_answer, get_answer


@pytest.mark.asyncio
async def test_create_answer_for_existing_question(async_db):
    # Сначала создаем вопрос
    question_data = QuestionCreate(text="Test question?")
    question = await create_question(async_db, question_data)

    # Затем создаем ответ на этот вопрос
    answer_data = AnswerCreate(
        text="Test answer",
        user_id="user-123"
    )
    answer = await create_answer(async_db, answer_data, question.id)

    assert answer.id is not None
    assert answer.text == "Test answer"
    assert answer.user_id == "user-123"
    assert answer.question_id == question.id


@pytest.mark.asyncio
async def test_create_answer_for_nonexistent_question(async_db):
    answer_data = AnswerCreate(
        text="Test answer",
        user_id="user-123"
    )
    # Пытаемся создать ответ для несуществующего вопроса
    answer = await create_answer(async_db, answer_data, 999)

    assert answer is None


@pytest.mark.asyncio
async def test_multiple_answers_from_same_user(async_db):
    # Создаем вопрос
    question_data = QuestionCreate(text="Another test question?")
    question = await create_question(async_db, question_data)

    # Создаем несколько ответов от одного пользователя
    answer_data1 = AnswerCreate(
        text="First answer",
        user_id="same-user"
    )
    answer1 = await create_answer(async_db, answer_data1, question.id)

    answer_data2 = AnswerCreate(
        text="Second answer",
        user_id="same-user"
    )
    answer2 = await create_answer(async_db, answer_data2, question.id)

    assert answer1.id is not None
    assert answer2.id is not None
    assert answer1.user_id == answer2.user_id
    assert answer1.question_id == answer2.question_id


@pytest.mark.asyncio
async def test_get_answer(async_db):
    # Создаем вопрос и ответ
    question_data = QuestionCreate(text="Question for get test")
    question = await create_question(async_db, question_data)

    answer_data = AnswerCreate(
        text="Answer to get",
        user_id="test-user"
    )
    created_answer = await create_answer(async_db, answer_data, question.id)

    # Получаем ответ по ID
    retrieved_answer = await get_answer(async_db, created_answer.id)

    assert retrieved_answer is not None
    assert retrieved_answer.id == created_answer.id
    assert retrieved_answer.text == "Answer to get"


@pytest.mark.asyncio
async def test_get_nonexistent_answer(async_db):
    # Пытаемся получить несуществующий ответ
    answer = await get_answer(async_db, 999)
    assert answer is None


@pytest.mark.asyncio
async def test_delete_answer(async_db):
    # Создаем вопрос и ответ
    question_data = QuestionCreate(text="Question for delete test")
    question = await create_question(async_db, question_data)

    answer_data = AnswerCreate(
        text="Answer to delete",
        user_id="delete-user"
    )
    created_answer = await create_answer(async_db, answer_data, question.id)

    # Удаляем ответ
    from app.crud import delete_answer
    deleted_answer = await delete_answer(async_db, created_answer.id)

    assert deleted_answer is not None
    assert deleted_answer.id == created_answer.id

    # Проверяем, что ответ действительно удален
    retrieved_answer = await get_answer(async_db, created_answer.id)
    assert retrieved_answer is None


@pytest.mark.asyncio
async def test_cascade_delete_question_with_answers(async_db):
    # Создаем вопрос
    question_data = QuestionCreate(text="Question for cascade delete")
    question = await create_question(async_db, question_data)

    # Создаем несколько ответов
    answer_data1 = AnswerCreate(
        text="Answer 1",
        user_id="user-1"
    )
    answer1 = await create_answer(async_db, answer_data1, question.id)

    answer_data2 = AnswerCreate(
        text="Answer 2",
        user_id="user-2"
    )
    answer2 = await create_answer(async_db, answer_data2, question.id)

    # Удаляем вопрос (должны удалиться и ответы каскадно)
    from app.crud import delete_question
    deleted_question = await delete_question(async_db, question.id)

    assert deleted_question is not None

    # Проверяем, что ответы тоже удалены
    from app.crud import get_answers_by_question
    remaining_answers = await get_answers_by_question(async_db, question.id)
    assert len(remaining_answers) == 0