from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app import crud, schemas
from typing import List

router = APIRouter()

@router.get("/", response_model=List[schemas.Question])
def read_questions(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    questions = crud.get_questions(db, skip=skip, limit=limit)
    return questions

@router.post("/", response_model=schemas.Question, status_code=status.HTTP_201_CREATED)
def create_question(
    question: schemas.QuestionCreate,
    db: Session = Depends(get_db)
):
    return crud.create_question(db, question)

@router.get("/{question_id}", response_model=schemas.Question)
def read_question(
    question_id: int,
    db: Session = Depends(get_db)
):
    db_question = crud.get_question(db, question_id)
    if db_question is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )
    return db_question

@router.delete("/{question_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_question(
    question_id: int,
    db: Session = Depends(get_db)
):
    db_question = crud.delete_question(db, question_id)
    if db_question is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )