from sqlalchemy.orm import Session
from app.models import Answer, Question
from app.schemas import AnswerCreate


def get_answers_by_question(db: Session, question_id: int):
    return db.query(Answer).filter(Answer.question_id == question_id).all()


def get_answer(db: Session, answer_id: int):
    return db.query(Answer).filter(Answer.id == answer_id).first()


def create_answer(db: Session, answer: AnswerCreate, question_id: int):
    # Check if question exists
    if not db.query(Question).filter(Question.id == question_id).first():
        return None

    db_answer = Answer(
        text=answer.text,
        user_id=answer.user_id,
        question_id=question_id
    )
    db.add(db_answer)
    db.commit()
    db.refresh(db_answer)
    return db_answer


def delete_answer(db: Session, answer_id: int):
    db_answer = get_answer(db, answer_id)
    if db_answer:
        db.delete(db_answer)
        db.commit()
    return db_answer