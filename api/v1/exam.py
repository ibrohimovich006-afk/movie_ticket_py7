from fastapi import APIRouter

from schema.exam import ExamGet


router = APIRouter(prefix="/exam")

exam: dict[int, ExamGet] = {   1: ExamGet(id=1, 
                                          group_id=1, 
                                          teacher_id=1, 
                                          duration=10, 
                                          start_time="2026, 3, 16, 19, 0, 0",
                                          end_time="2026, 3, 16, 19,21, 0")}

@router.get("/exam_id", response_model=ExamGet)
def get_exam(exam_id: int) -> ExamGet:
    return list(exam.values()) 