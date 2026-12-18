from fastapi import FastAPI
from database import engine,Base,get_db
from sqlalchemy.orm import Session
from fastapi import Depends
from schemas import Taskcreate, Taskresponse
from models import Task

app = FastAPI(
    title="Employee Task Management System"
)

Base.metadata.create_all(bind=engine)

@app.post("/tasks/", response_model=Taskresponse)
def create_task(
    task: Taskcreate,
    db: Session = Depends(get_db)
):
    new_task = Task(
        title=task.title,
        description=task.description,
        employee_id=task.employee_id,
        assigned_by=task.assigned_by
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task

@app.get("/tasks/",response_model=list[Taskresponse])
def get_tasks(db: Session = Depends(get_db)):
    tasks=db.query(Task).all()
    return tasks

@app.get("/tasks",response_model=list[Taskresponse])
def get_employee_tasks(
    employee_id: int,
    db: Session = Depends(get_db)
):

    tasks = db.query(Task).filter(                                         
        Task.employee_id == employee_id
    ).all()

    return tasks

@app.put("/tasks", response_model=Taskresponse)
def update_task_status(
    task_id: int,
    status: str,
    db: Session = Depends(get_db)
):
    task = db.query(Task).filter(Task.task_id == task_id).first()

    if not task:
        return "Task not found"

    task.status = status
    db.commit()
    db.refresh(task)

    return task

@app.delete("/tasks")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    task = db.query(Task).filter(Task.task_id == task_id).first()

    if not task:
        return "Task not found"

    db.delete(task)
    db.commit()

    return "Task deleted successfully"