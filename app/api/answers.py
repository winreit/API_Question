from fastapi import APIRouter, Depends, HTTPException, status, Path
from sqlalchemy.orm import Session
from app.database import get_db
from app import crud, schemas

router = APIRouter()

@router.post("/questions/{question_id}/answers/",
             response_model=schemas.Answer,
             status_code=status.HTTP_201_CREATED)
def create_answer(
    answer: schemas.AnswerCreate,
    question_id: int = Path(..., gt=0),
    db: Session = Depends(get_db)
):
    db_answer = crud.create_answer(db, answer, question_id)
    if db_answer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )
    return db_answer

@router.get("/{answer_id}", response_model=schemas.Answer)
def read_answer(
    answer_id: int = Path(..., gt=0),
    db: Session = Depends(get_db)
):
    db_answer = crud.get_answer(db, answer_id)
    if db_answer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Answer not found"
        )
    return db_answer

@router.delete("/{answer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_answer(
    answer_id: int = Path(..., gt=0),
    db: Session = Depends(get_db)
):
    db_answer = crud.delete_answer(db, answer_id)
    if db_answer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Answer not found"
        )